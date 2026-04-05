# -*- coding: utf-8 -*-
"""
认证 API
注册、登录、刷新令牌
"""

import re
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token
from app.models.user import User, UserRole
from app.models.tenant import Tenant
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserInfo
from app.services.tenant_init import init_tenant_data

router = APIRouter()


@router.post("/register", response_model=TokenResponse)
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """
    注册新用户
    如果提供了 company_name，同时创建租户（该用户成为租户管理员）
    """
    # 检查邮箱是否已存在
    existing = await db.execute(select(User).where(User.email == req.email))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="该邮箱已注册")

    tenant_id = None
    tenant_slug = None

    # 同时注册公司（创建租户）
    if req.company_name and req.company_slug:
        # 验证 slug 格式
        if not re.match(r'^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$', req.company_slug):
            raise HTTPException(status_code=400, detail="公司标识只能包含小写字母、数字和连字符，长度4-50")

        # 检查 slug 是否已被占用
        existing_tenant = await db.execute(
            select(Tenant).where(Tenant.slug == req.company_slug)
        )
        if existing_tenant.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="该公司标识已被占用")

        # 创建租户
        tenant = Tenant(name=req.company_name, slug=req.company_slug, email=req.email)
        db.add(tenant)
        await db.flush()  # 获取 tenant.id
        tenant_id = tenant.id
        tenant_slug = tenant.slug

        # 初始化租户基础数据（从平台模板复制）
        await init_tenant_data(db, tenant_id)

    # 创建用户
    user = User(
        email=req.email,
        hashed_password=hash_password(req.password),
        username=req.username or req.email.split("@")[0],
        tenant_id=tenant_id,
        role=UserRole.TENANT_ADMIN if tenant_id else UserRole.TENANT_STAFF,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    # 生成令牌
    token_data = {"sub": str(user.id), "tenant_id": tenant_id}
    return TokenResponse(
        access_token=create_access_token(token_data),
        refresh_token=create_refresh_token(token_data),
        user=UserInfo(
            id=user.id,
            email=user.email,
            username=user.username,
            role=user.role.value,
            tenant_id=user.tenant_id,
            tenant_slug=tenant_slug,
        ),
    )


@router.post("/login", response_model=TokenResponse)
async def login(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    """用户登录"""
    result = await db.execute(select(User).where(User.email == req.email))
    user = result.scalar_one_or_none()

    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="邮箱或密码错误")

    if not user.is_active:
        raise HTTPException(status_code=403, detail="账号已停用")

    # 获取租户 slug
    tenant_slug = None
    if user.tenant_id:
        tenant_result = await db.execute(
            select(Tenant.slug).where(Tenant.id == user.tenant_id)
        )
        tenant_slug = tenant_result.scalar_one_or_none()

    # 更新最后登录时间
    from datetime import datetime, timezone
    user.last_login_at = datetime.now(timezone.utc)
    await db.commit()

    token_data = {"sub": str(user.id), "tenant_id": user.tenant_id}
    return TokenResponse(
        access_token=create_access_token(token_data),
        refresh_token=create_refresh_token(token_data),
        user=UserInfo(
            id=user.id,
            email=user.email,
            username=user.username,
            role=user.role.value,
            tenant_id=user.tenant_id,
            tenant_slug=tenant_slug,
        ),
    )
