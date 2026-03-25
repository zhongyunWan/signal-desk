# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目简介

Signal Desk 是一个链接收藏 REST API 服务，基于 FastAPI + SQLAlchemy 2.0 + MySQL 8.0 构建，使用 Docker Compose 编排。

## 常用命令

### Docker 方式运行
```bash
docker-compose up -d          # 启动 MySQL + API 容器
docker-compose down            # 停止所有容器
```

### 本地运行
```bash
pip install -r requirements.txt
# 需要本地已有运行中的 MySQL 实例 (localhost:3306)
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

API 文档地址：`http://localhost:8000/docs`

### 测试和 lint 工具尚未配置。

## 架构

标准分层 FastAPI CRUD 服务：

- **`app/main.py`** — FastAPI 应用入口，定义所有路由（POST/GET/DELETE `/links`）。启动时通过 `Base.metadata.create_all()` 自动建表。
- **`app/models.py`** — SQLAlchemy 2.0 ORM 模型，使用 `Mapped` 类型注解。目前唯一模型：`Link`（对应 `links` 表）。
- **`app/schemas.py`** — Pydantic v2 请求/响应 schema。使用 `HttpUrl` 校验 URL 格式，启用 `from_attributes = True` 支持 ORM 模式。
- **`app/database.py`** — 数据库引擎和会话管理。通过 `DATABASE_URL` 环境变量配置连接串（默认 `mysql+pymysql://root:signal_desk@localhost/signal_desk`）。`get_db()` 作为 FastAPI 依赖注入管理会话生命周期。

## 关键技术细节

- Python 3.12，SQLAlchemy 2.0 风格（`DeclarativeBase`、`Mapped`），Pydantic v2
- MySQL 8.0，使用 PyMySQL 纯 Python 驱动
- 无数据库迁移工具（未引入 Alembic）——表结构由模型自动创建
- 无认证/鉴权机制
- 尚无 UPDATE 端点（目前仅支持 CREATE、READ、LIST、DELETE）
