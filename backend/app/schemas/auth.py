# -*- coding: utf-8 -*-
"""认证相关数据模型"""

from pydantic import BaseModel, EmailStr
from typing import Optional


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    username: Optional[str] = None
    # 租户注册时同时创建公司
    company_name: Optional[str] = None
    company_slug: Optional[str] = None


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: "UserInfo"


class UserInfo(BaseModel):
    id: int
    email: str
    username: Optional[str]
    role: str
    tenant_id: Optional[int]
    tenant_slug: Optional[str] = None

    class Config:
        from_attributes = True
