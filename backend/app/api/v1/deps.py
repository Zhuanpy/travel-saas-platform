# -*- coding: utf-8 -*-
"""
API 公共依赖
获取当前用户、验证权限等
"""

from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import oauth2_scheme, decode_token
from app.models.user import User, UserRole


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """获取当前登录用户"""
    payload = decode_token(token)
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="无效的令牌")

    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()

    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="用户不存在或已停用")
    return user


async def require_platform_admin(user: User = Depends(get_current_user)) -> User:
    """要求平台管理员权限"""
    if user.role != UserRole.PLATFORM_ADMIN:
        raise HTTPException(status_code=403, detail="需要平台管理员权限")
    return user


async def require_tenant_admin(user: User = Depends(get_current_user)) -> User:
    """要求租户管理员权限"""
    if user.role not in (UserRole.TENANT_ADMIN, UserRole.PLATFORM_ADMIN):
        raise HTTPException(status_code=403, detail="需要管理员权限")
    return user
