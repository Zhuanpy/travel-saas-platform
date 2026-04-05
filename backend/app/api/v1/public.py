# -*- coding: utf-8 -*-
"""
租户公开页面 API
路径: /api/v1/t/{slug}/...
访客无需登录即可访问
"""

from typing import List
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.tenant import Tenant
from app.models.base_data import BusinessType
from app.schemas.tenant import TenantPublicInfo

router = APIRouter()


async def get_tenant_by_slug(slug: str, db: AsyncSession) -> Tenant:
    """根据 slug 获取租户，不存在则返回 404"""
    result = await db.execute(
        select(Tenant).where(Tenant.slug == slug, Tenant.is_active == True)
    )
    tenant = result.scalar_one_or_none()
    if not tenant:
        raise HTTPException(status_code=404, detail="公司不存在或已停用")
    return tenant


@router.get("/{slug}", response_model=TenantPublicInfo)
async def tenant_home(slug: str, db: AsyncSession = Depends(get_db)):
    """
    租户首页信息
    示例: GET /api/v1/t/acme-travel
    """
    tenant = await get_tenant_by_slug(slug, db)
    return tenant


@router.get("/{slug}/services")
async def tenant_services(slug: str, db: AsyncSession = Depends(get_db)):
    """
    租户提供的业务类型/服务列表
    示例: GET /api/v1/t/acme-travel/services
    """
    tenant = await get_tenant_by_slug(slug, db)

    result = await db.execute(
        select(BusinessType)
        .where(
            BusinessType.tenant_id == tenant.id,
            BusinessType.is_active == True,
        )
        .order_by(BusinessType.sort_order)
    )
    services = result.scalars().all()

    return {
        "company": tenant.name,
        "services": [
            {
                "code": s.code,
                "name": s.name,
                "name_cn": s.name_cn,
                "icon": s.icon,
            }
            for s in services
        ],
    }


@router.get("/{slug}/contact")
async def tenant_contact(slug: str, db: AsyncSession = Depends(get_db)):
    """
    租户联系信息
    示例: GET /api/v1/t/acme-travel/contact
    """
    tenant = await get_tenant_by_slug(slug, db)
    return {
        "company": tenant.name,
        "email": tenant.email,
        "phone": tenant.phone,
        "address": tenant.address,
        "country": tenant.country,
    }
