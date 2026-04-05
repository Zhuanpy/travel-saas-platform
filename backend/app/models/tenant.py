# -*- coding: utf-8 -*-
"""
租户模型
每个注册的旅行社/公司是一个租户
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, JSON
from app.core.database import Base


class Tenant(Base):
    """租户（旅行社/公司）"""
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # 基本信息
    name = Column(String(100), nullable=False, comment="公司名称")
    slug = Column(String(50), unique=True, nullable=False, index=True, comment="URL标识，如 acme-travel")
    custom_domain = Column(String(100), unique=True, nullable=True, comment="自定义域名")

    # 品牌定制
    logo_path = Column(String(200), nullable=True, comment="Logo 路径")
    theme_color = Column(String(7), default="#1890ff", comment="主题色")
    description = Column(Text, nullable=True, comment="公司简介")

    # 联系信息
    email = Column(String(100), nullable=True, comment="公司邮箱")
    phone = Column(String(30), nullable=True, comment="联系电话")
    address = Column(String(200), nullable=True, comment="公司地址")
    country = Column(String(50), default="Singapore", comment="所在国家")

    # 套餐与状态
    plan = Column(String(20), default="free", comment="套餐：free/basic/pro/enterprise")
    is_active = Column(Boolean, default=True, comment="是否启用")
    max_users = Column(Integer, default=5, comment="最大用户数")
    max_projects = Column(Integer, default=100, comment="最大项目数")

    # 时间
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"<Tenant {self.slug}: {self.name}>"


class TenantSettings(Base):
    """租户个性化配置"""
    __tablename__ = "tenant_settings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tenant_id = Column(Integer, nullable=False, index=True, comment="租户 ID")

    # 业务配置
    default_currency = Column(String(5), default="SGD", comment="默认货币")
    invoice_prefix = Column(String(10), default="INV", comment="发票编号前缀")
    receipt_prefix = Column(String(10), default="REC", comment="收据编号前缀")
    fiscal_year_start = Column(Integer, default=1, comment="财年起始月份")

    # 功能开关
    features = Column(JSON, default=dict, comment="功能开关，如 {'flight': true, 'visa': true, 'tour': true}")

    # 邮件配置
    mail_server = Column(String(100), nullable=True)
    mail_port = Column(Integer, nullable=True)
    mail_username = Column(String(100), nullable=True)
    mail_password = Column(String(200), nullable=True)
    mail_sender = Column(String(100), nullable=True)
