# -*- coding: utf-8 -*-
"""
应用配置管理
从环境变量加载，支持 .env 文件
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """全局配置"""

    # 应用
    APP_NAME: str = "TravelSaaS"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "change-this-to-a-random-secret-key"

    # 数据库
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/travel_saas"

    @property
    def SYNC_DATABASE_URL(self) -> str:
        """同步数据库 URL（用于 Alembic 迁移）"""
        return self.DATABASE_URL.replace("+asyncpg", "+psycopg2")

    # JWT 认证
    JWT_SECRET_KEY: str = "change-this-to-another-random-key"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # 文件存储
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE: int = 16 * 1024 * 1024  # 16MB

    # 平台管理员邮箱（首次启动时自动创建）
    PLATFORM_ADMIN_EMAIL: Optional[str] = None
    PLATFORM_ADMIN_PASSWORD: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
