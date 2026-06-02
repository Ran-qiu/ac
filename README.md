# FastAPI 任务管理模板（严格分层）

这是一个面向“任务管理系统”的 FastAPI 可扩展模板，包含：

- 严格分层：API / Service / Repository / Domain
- 明确状态机：限制任务状态流转
- 前端模板：任务管理展示与操作页面（单文件）

## 目录结构

```text
.
├─ app/
│  ├─ main.py
│  ├─ api/
│  │  ├─ deps.py
│  │  ├─ router.py
│  │  └─ v1/
│  │     ├─ router.py
│  │     └─ endpoints/
│  │        ├─ health.py
│  │        └─ tasks.py
│  ├─ domain/
│  │  └─ task.py
│  ├─ models/
│  │  └─ task.py
│  ├─ schemas/
│  │  └─ task.py
│  ├─ repositories/
│  │  ├─ task_repository.py
│  │  └─ in_memory_task_repository.py
│  ├─ services/
│  │  └─ task_service.py
│  └─ templates/
│     └─ task_dashboard.html
├─ tests/
├─ scripts/
└─ docs/
```

## 严格约束点

- 状态只允许以下流转：
  - `todo -> in_progress | blocked`
  - `in_progress -> done | blocked`
  - `blocked -> todo | in_progress`
  - `done` 不可再流转
- 非法流转返回 `409 Conflict`
- 任务不存在返回 `404 Not Found`

## API（v1）

- `GET /api/v1/health`
- `GET /api/v1/tasks`
- `POST /api/v1/tasks`
- `GET /api/v1/tasks/{task_id}`
- `PATCH /api/v1/tasks/{task_id}`
- `PATCH /api/v1/tasks/{task_id}/status`
- `DELETE /api/v1/tasks/{task_id}`

## 前端模板

- 页面文件：`app/templates/task_dashboard.html`
- 默认首页：`GET /`
- 功能：新建任务、列表展示、状态流转、删除任务、实时刷新

## 说明

当前仓储实现为内存版（`InMemoryTaskRepository`），后续可平滑替换为 MySQL/PostgreSQL 实现，不影响 API 与服务层结构。
