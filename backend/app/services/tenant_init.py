# -*- coding: utf-8 -*-
"""
租户初始化服务
注册新租户时，将平台模板数据复制为租户自有数据
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.tenant import Tenant, TenantSettings
from app.models.base_data import BusinessType, ChartOfAccount, EmailTemplate


async def init_tenant_data(session: AsyncSession, tenant_id: int):
    """
    将平台模板数据复制给新租户
    只复制 tenant_id=NULL 的模板数据
    """
    await _copy_business_types(session, tenant_id)
    await _copy_chart_of_accounts(session, tenant_id)
    await _copy_email_templates(session, tenant_id)
    await _create_default_settings(session, tenant_id)
    await session.flush()


async def _copy_business_types(session: AsyncSession, tenant_id: int):
    """复制业务类型模板"""
    result = await session.execute(
        select(BusinessType).where(BusinessType.tenant_id == None)
    )
    templates = result.scalars().all()

    for t in templates:
        copy = BusinessType(
            tenant_id=tenant_id,
            code=t.code,
            name=t.name,
            name_cn=t.name_cn,
            icon=t.icon,
            sort_order=t.sort_order,
            source="system",
        )
        session.add(copy)


async def _copy_chart_of_accounts(session: AsyncSession, tenant_id: int):
    """复制会计科目模板"""
    result = await session.execute(
        select(ChartOfAccount).where(ChartOfAccount.tenant_id == None)
    )
    templates = result.scalars().all()

    for t in templates:
        copy = ChartOfAccount(
            tenant_id=tenant_id,
            code=t.code,
            name=t.name,
            category=t.category,
            parent_code=t.parent_code,
            source="system",
        )
        session.add(copy)


async def _copy_email_templates(session: AsyncSession, tenant_id: int):
    """复制邮件模板"""
    result = await session.execute(
        select(EmailTemplate).where(EmailTemplate.tenant_id == None)
    )
    templates = result.scalars().all()

    for t in templates:
        copy = EmailTemplate(
            tenant_id=tenant_id,
            code=t.code,
            name=t.name,
            subject=t.subject,
            body=t.body,
            source="system",
        )
        session.add(copy)


async def _create_default_settings(session: AsyncSession, tenant_id: int):
    """创建默认租户配置"""
    default_settings = TenantSettings(
        tenant_id=tenant_id,
        default_currency="SGD",
        features={
            "flight": True,
            "visa": True,
            "tour": True,
            "finance": True,
        },
    )
    session.add(default_settings)
