# -*- coding: utf-8 -*-
"""租户相关数据模型"""

from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class TenantCreate(BaseModel):
    name: str
    slug: str
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    country: str = "Singapore"
    plan: str = "free"


class TenantUpdate(BaseModel):
    name: Optional[str] = None
    logo_path: Optional[str] = None
    theme_color: Optional[str] = None
    description: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class TenantResponse(BaseModel):
    id: int
    name: str
    slug: str
    logo_path: Optional[str]
    theme_color: str
    description: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    plan: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class TenantPublicInfo(BaseModel):
    """租户公开信息（访客可见）"""
    name: str
    slug: str
    logo_path: Optional[str]
    theme_color: str
    description: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    country: Optional[str]

    class Config:
        from_attributes = True
