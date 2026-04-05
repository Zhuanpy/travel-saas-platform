# -*- coding: utf-8 -*-
"""
平台管理员 - 租户管理 API
管理所有租户、创建基础数据模板
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.tenant import Tenant
from app.models.user import User
from app.models.base_data import BusinessType
from app.schemas.tenant import TenantCreate, TenantUpdate, TenantResponse
from app.api.v1.deps import require_platform_admin

router = APIRouter()


@router.get("/", response_model=List[TenantResponse])
async def list_tenants(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_platform_admin),
):
    """列出所有租户（平台管理员）"""
    result = await db.execute(select(Tenant).order_by(Tenant.created_at.desc()))
    return result.scalars().all()


@router.post("/", response_model=TenantResponse)
async def create_tenant(
    data: TenantCreate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_platform_admin),
):
    """创建新租户（平台管理员）"""
    # 检查 slug 是否已存在
    existing = await db.execute(select(Tenant).where(Tenant.slug == data.slug))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="该标识已被占用")

    tenant = Tenant(**data.model_dump())
    db.add(tenant)
    await db.commit()
    await db.refresh(tenant)

    # 初始化基础数据
    from app.services.tenant_init import init_tenant_data
    await init_tenant_data(db, tenant.id)
    await db.commit()

    return tenant


@router.patch("/{tenant_id}", response_model=TenantResponse)
async def update_tenant(
    tenant_id: int,
    data: TenantUpdate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_platform_admin),
):
    """更新租户信息（平台管理员）"""
    result = await db.execute(select(Tenant).where(Tenant.id == tenant_id))
    tenant = result.scalar_one_or_none()
    if not tenant:
        raise HTTPException(status_code=404, detail="租户不存在")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(tenant, key, value)

    await db.commit()
    await db.refresh(tenant)
    return tenant


# --- 平台基础数据模板管理 ---

@router.get("/base-data/business-types")
async def list_template_business_types(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_platform_admin),
):
    """查看平台模板业务类型"""
    result = await db.execute(
        select(BusinessType)
        .where(BusinessType.tenant_id == None)
        .order_by(BusinessType.sort_order)
    )
    return result.scalars().all()


@router.post("/base-data/business-types")
async def create_template_business_type(
    code: str,
    name: str,
    name_cn: str = None,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_platform_admin),
):
    """创建平台模板业务类型（所有新租户将自动获得）"""
    bt = BusinessType(
        tenant_id=None,
        code=code,
        name=name,
        name_cn=name_cn,
        source="system",
    )
    db.add(bt)
    await db.commit()
    await db.refresh(bt)
    return bt
