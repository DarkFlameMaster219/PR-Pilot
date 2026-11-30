# PR-Pilot 任务进度与接口契约看板（TASK_BOARD）

> 当前阶段：**第 1 周 · 纯 Python 内核 + Git 协作起步（零前端零 Docker）**

## 1. 第 1 周任务进度表

| 任务 | 内容 | 状态 | 负责 / 协作方式 |
| :--- | :--- | :--- | :--- |
| 任务 1 | 建仓 + `main` 保护分支 + 首次 PR 与冲突解决演练 | ✅ 已完成 | PR #1 / #2 已 Squash Merge |
| 任务 2 | 双 AI 对齐底座 + `.gitignore` + 最小 FastAPI `/health` | 🔄 进行中 | 角色 A 提交 PR，角色 B Review 并本地复现 |
| 任务 3 | 定稿 Pydantic v2 接口契约 + A 拉取 PR Diff / B 回写评论 | ⏳ 待开始 | A / B 并行开发 |
| 任务 4 | 接入 DeepSeek 结构化 JSON 输出 + 端到端测试 PR 审查闭环 | ⏳ 待开始 | A / B 联调验收 |

## 2. 当前任务明细：第 1 周 · 任务 2
- **工作分支**：`chore/init-docs-and-backend` → 合入目标：`dev`
- **PR 标题**：`chore: init AGENTS doc, task board and minimal FastAPI health endpoint`
- **角色 A（TY）待办**：
  1. 合入协作文档与基础安全配置（`AGENTS.md`、`docs/TASK_BOARD.md`、`.gitignore`、`backend/.env.example`、`backend/requirements.txt`）；
  2. 亲手创建 `backend/app/__init__.py` 与最小 `backend/app/main.py`，在本地 `.venv` 启动 Uvicorn 并验证 `GET /health` 与 `/docs`；
  3. 确认 `git status` 未包含 `.venv/` 与 `.env` 后提交并向 `dev` 发起 PR。
- **角色 B（xl）待办（Review & 本地环境同步）**：
  1. **Review PR 检查 2 个问题**：
     - `.gitignore` 是否正确忽略了 `.env` 和 `.venv/`，PR 的 `Files changed` 中是否混入了真实密钥或虚拟环境目录？
     - `backend/requirements.txt` 是否只包含当前使用的 `fastapi` 与 `uvicorn`，没有违规引入多余框架或冗余依赖？
  2. 评论区提 1 个确认问题 → `Approve` → **Squash and merge** → 删除远端源分支；
  3. 本地切回 `dev` 并 `git pull origin dev`，将仓库的 `AGENTS.md` 和 `docs/TASK_BOARD.md` 发给 WorkBuddy 同步上下文；
  4. 按 `backend/requirements.txt` 在自己电脑创建 `.venv` 并启动 FastAPI，确认 `http://127.0.0.1:8000/health` 返回一致。

## 3. 已定稿接口契约（持续更新）

### 3.1 健康检查接口（任务 2 定稿）
- **Endpoint**：`GET /health`
- **Status Code**：`200 OK`
- **Response JSON**：
```json
{
  "status": "ok",
  "service": "pr-pilot"
}
```

> 后续 PR 审查触发接口与结构化问题 Schema（Pydantic v2）将在 **任务 3** 开始时定稿并同步更新至此文档。
