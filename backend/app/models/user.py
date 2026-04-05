# -*- coding: utf-8 -*-
"""
用户模型
支持平台管理员 + 租户管理员 + 租户员工 三级角色
"""

import enum
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from app.core.database import Base


class UserRole(str, enum.Enum):
    """用户角色"""
    PLATFORM_ADMIN = "platform_admin"   # 平台超级管理员
    TENANT_ADMIN = "tenant_admin"       # 租户管理员（公司老板）
    TENANT_STAFF = "tenant_staff"       # 租户员工
    TENANT_MEMBER = "tenant_member"     # 租户客户（会员）


class User(Base):
    """用户"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # 所属租户（平台管理员为 NULL）
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=True, index=True, comment="所属租户")

    # 账号信息
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(200), nullable=False)
    username = Column(String(50), nullable=True, comment="显示名称")
    phone = Column(String(30), nullable=True)

    # 角色与权限
    role = Column(Enum(UserRole), default=UserRole.TENANT_STAFF, comment="角色")
    staff_level = Column(Integer, default=1, comment="员工级别：1=普通 2=主管")

    # 状态
    is_active = Column(Boolean, default=True)
    last_login_at = Column(DateTime, nullable=True)

    # 时间
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    @property
    def is_platform_admin(self) -> bool:
        return self.role == UserRole.PLATFORM_ADMIN

    @property
    def is_tenant_admin(self) -> bool:
        return self.role == UserRole.TENANT_ADMIN

    def __repr__(self):
        return f"<User {self.email} role={self.role}>"
