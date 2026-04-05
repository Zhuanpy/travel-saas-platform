# -*- coding: utf-8 -*-
"""
租户识别中间件
从 URL 路径 /t/{slug}/ 或自定义域名识别当前租户
"""

import re
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from sqlalchemy import select

from app.core.tenancy import set_current_tenant, clear_current_tenant
from app.core.database import AsyncSessionLocal

# 匹配 /t/{slug} 或 /api/v1/t/{slug} 路径
TENANT_PATH_PATTERN = re.compile(r"^(?:/api/v1)?/t/([a-zA-Z0-9_-]+)")

# 不需要租户识别的路径前缀
PUBLIC_PATHS = [
    "/api/v1/auth/",
    "/api/v1/platform/",
    "/docs",
    "/openapi.json",
    "/health",
]


class TenantMiddleware(BaseHTTPMiddleware):
    """
    租户识别中间件
    优先从 URL 路径识别，其次从自定义域名识别
    """

    async def dispatch(self, request: Request, call_next):
        # 公共路径不需要租户识别
        path = request.url.path
        if any(path.startswith(p) for p in PUBLIC_PATHS):
            clear_current_tenant()
            return await call_next(request)

        tenant_id = None
        tenant_slug = None

        # 方式1：从路径提取 /t/{slug}/
        match = TENANT_PATH_PATTERN.match(path)
        if match:
            slug = match.group(1)
            tenant_info = await self._get_tenant_by_slug(slug)
            if tenant_info:
                tenant_id, tenant_slug = tenant_info

        # 方式2：从自定义域名匹配
        if not tenant_id:
            host = request.headers.get("host", "").split(":")[0]
            tenant_info = await self._get_tenant_by_domain(host)
            if tenant_info:
                tenant_id, tenant_slug = tenant_info

        # 设置租户上下文
        if tenant_id:
            set_current_tenant(tenant_id, tenant_slug)
            request.state.tenant_id = tenant_id
            request.state.tenant_slug = tenant_slug
        else:
            clear_current_tenant()
            request.state.tenant_id = None
            request.state.tenant_slug = None

        response = await call_next(request)
        clear_current_tenant()
        return response

    async def _get_tenant_by_slug(self, slug: str):
        """通过 slug 查找租户"""
        from app.models.tenant import Tenant

        async with AsyncSessionLocal() as session:
            result = await session.execute(
                select(Tenant.id, Tenant.slug).where(
                    Tenant.slug == slug,
                    Tenant.is_active == True,
                )
            )
            row = result.first()
            return (row.id, row.slug) if row else None

    async def _get_tenant_by_domain(self, domain: str):
        """通过自定义域名查找租户"""
        from app.models.tenant import Tenant

        async with AsyncSessionLocal() as session:
            result = await session.execute(
                select(Tenant.id, Tenant.slug).where(
                    Tenant.custom_domain == domain,
                    Tenant.is_active == True,
                )
            )
            row = result.first()
            return (row.id, row.slug) if row else None
