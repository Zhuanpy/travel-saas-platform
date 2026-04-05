# -*- coding: utf-8 -*-
"""
基础数据模型
平台管理员创建模板（tenant_id=NULL），租户注册时复制为自有数据
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from app.core.database import Base


class BusinessType(Base):
    """
    业务类型（机票、签证、旅游等）
    tenant_id=NULL 表示平台模板，有值表示租户自有数据
    """
    __tablename__ = "business_types"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=True, index=True, comment="租户ID，NULL=平台模板")

    code = Column(String(50), nullable=False, comment="类型代码：flight/visa/tour 等")
    name = Column(String(100), nullable=False, comment="英文名称")
    name_cn = Column(String(100), nullable=True, comment="中文名称")
    icon = Column(String(50), nullable=True, comment="图标名")
    sort_order = Column(Integer, default=0, comment="排序")
    is_active = Column(Boolean, default=True)
    source = Column(String(20), default="system", comment="来源：system=平台复制 / custom=租户自建")

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class ChartOfAccount(Base):
    """
    会计科目表
    平台预置标准科目，租户可自定义
    """
    __tablename__ = "chart_of_accounts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=True, index=True)

    code = Column(String(20), nullable=False, comment="科目代码")
    name = Column(String(100), nullable=False, comment="科目名称")
    category = Column(String(50), nullable=False, comment="科目类别：asset/liability/equity/revenue/expense")
    parent_code = Column(String(20), nullable=True, comment="上级科目代码")
    is_active = Column(Boolean, default=True)
    source = Column(String(20), default="system")

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class EmailTemplate(Base):
    """
    邮件模板
    平台预置，租户可修改
    """
    __tablename__ = "email_templates"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=True, index=True)

    code = Column(String(50), nullable=False, comment="模板代码：invoice_email / booking_confirm 等")
    name = Column(String(100), nullable=False, comment="模板名称")
    subject = Column(String(200), nullable=False, comment="邮件主题")
    body = Column(Text, nullable=False, comment="邮件正文，支持 {变量} 占位符")
    is_active = Column(Boolean, default=True)
    source = Column(String(20), default="system")

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
