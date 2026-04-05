# -*- coding: utf-8 -*-
"""
多租户核心逻辑
租户上下文管理 + 自动数据隔离
"""

from contextvars import ContextVar
from typing import Optional

# 当前请求的租户上下文（线程/协程安全）
_current_tenant_id: ContextVar[Optional[int]] = ContextVar("current_tenant_id", default=None)
_current_tenant_slug: ContextVar[Optional[str]] = ContextVar("current_tenant_slug", default=None)


def get_current_tenant_id() -> Optional[int]:
    """获取当前租户 ID"""
    return _current_tenant_id.get()


def get_current_tenant_slug() -> Optional[str]:
    """获取当前租户 slug"""
    return _current_tenant_slug.get()


def set_current_tenant(tenant_id: int, slug: str):
    """设置当前租户上下文"""
    _current_tenant_id.set(tenant_id)
    _current_tenant_slug.set(slug)


def clear_current_tenant():
    """清除当前租户上下文"""
    _current_tenant_id.set(None)
    _current_tenant_slug.set(None)
