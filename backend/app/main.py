# -*- coding: utf-8 -*-
"""
FastAPI 应用入口
Travel SaaS Platform
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db
from app.middleware.tenant import TenantMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期：启动时初始化数据库"""
    await init_db()
    print(f"✅ {settings.APP_NAME} 启动成功")
    yield
    print(f"🛑 {settings.APP_NAME} 已关闭")


app = FastAPI(
    title=settings.APP_NAME,
    description="旅游行业 SaaS 平台 API",
    version="0.1.0",
    docs_url="/docs",
    lifespan=lifespan,
)

# CORS 跨域配置（开发环境允许所有来源）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 多租户识别中间件
app.add_middleware(TenantMiddleware)


# 健康检查
@app.get("/health")
async def health_check():
    return {"status": "ok", "app": settings.APP_NAME}


# 注册 API 路由
from app.api.v1 import auth, tenants, public

app.include_router(auth.router, prefix="/api/v1/auth", tags=["认证"])
app.include_router(tenants.router, prefix="/api/v1/platform/tenants", tags=["平台-租户管理"])
app.include_router(public.router, prefix="/api/v1/t", tags=["租户公开页面"])
