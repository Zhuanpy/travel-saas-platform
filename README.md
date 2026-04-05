# Travel SaaS Platform

旅游行业 SaaS 管理平台 — 为旅行社提供多租户一站式解决方案。

## 技术栈

| 层 | 技术 |
|----|------|
| 后端 | FastAPI + SQLAlchemy 2.0 + PostgreSQL |
| 前端 | Vue 3 + Vite + Element Plus + Pinia |
| 部署 | Docker + Nginx |

## 快速开始

### Docker 方式（推荐）

```bash
docker-compose up -d
```

- 前端: http://localhost:3000
- 后端 API: http://localhost:8000
- API 文档: http://localhost:8000/docs

### 本地开发

**后端：**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env 配置数据库连接
uvicorn app.main:app --reload
```

**前端：**
```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
travel-saas-platform/
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI 入口
│   │   ├── core/              # 配置、数据库、认证、多租户
│   │   ├── models/            # SQLAlchemy 数据模型
│   │   ├── api/v1/            # API 路由
│   │   ├── schemas/           # Pydantic 数据验证
│   │   ├── services/          # 业务逻辑
│   │   └── middleware/        # 中间件（租户识别）
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── views/             # 页面组件
│   │   ├── layouts/           # 布局组件
│   │   ├── stores/            # Pinia 状态管理
│   │   ├── api/               # API 请求封装
│   │   └── router/            # 路由配置
│   └── package.json
└── docker-compose.yml
```

## 多租户架构

- 路径路由: `/t/{slug}/` — 每个租户有独立 URL
- 数据隔离: 共享数据库 + `tenant_id` 字段
- 基础数据: 平台管理员创建模板，租户注册时自动复制

## API 路由

| 路径 | 说明 |
|------|------|
| `POST /api/v1/auth/register` | 注册（可同时创建公司） |
| `POST /api/v1/auth/login` | 登录 |
| `GET /api/v1/t/{slug}` | 租户公开首页 |
| `GET /api/v1/t/{slug}/services` | 租户服务列表 |
| `GET /api/v1/platform/tenants/` | 平台管理 - 租户列表 |
