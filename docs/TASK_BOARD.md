# PR-Pilot 任务进度与接口契约看板（TASK_BOARD）

> 当前阶段：**第 1 周 · 纯 Python 内核 + Git 协作起步（零前端零 Docker）**

## 1. 第 1 周任务进度表

| 任务 | 内容 | 状态 | 负责 / 协作方式 |
| :--- | :--- | :--- | :--- |
| 任务 1 | 建仓 + `main` 保护分支 + 首次 PR 与冲突解决演练 | ✅ 已完成 | PR #1 / #2 已 Squash Merge |
| 任务 2 | 双 AI 对齐底座 + `.gitignore` + 最小 FastAPI `/health` | ✅ 已完成 | PR #3 已 Squash Merge |
| 任务 3.1 | 定稿 Pydantic v2 数据契约 + 共享依赖 | 🔄 进行中 | 角色 A 分支 `feat/review-schemas` |
| 任务 3.2 | A 写拉取 PR Diff / B 写 PR 评论回写 | ⏳ 待开始 | 待 3.1 合入后 A/B 零冲突并行 |
| 任务 4 | 接入 DeepSeek 结构化 JSON 输出 + 端到端测试 PR 闭环 | ⏳ 待开始 | A / B 联调验收 |

## 2. 当前任务明细：第 1 周 · 任务 3

### 2.1 任务 3.1（契约先行，当前执行）
- **工作分支**：`feat/review-schemas` → 合入目标：`dev`
- **PR 标题**：`feat: define Pydantic v2 review schemas and shared deps`
- **角色 A（TY）待办**：更新看板与 `requirements.txt`，手写 `backend/app/schemas/review.py` 并本地验证 Pydantic 校验后提 PR。
- **角色 B（xl）Review 检查 2 个问题**：
  1. `review.py` 中 4 个 Pydantic 模型字段名与本文件第 `3.2` 节契约是否完全一致、无拼写偏差？
  2. `backend/requirements.txt` 是否仅新增 `httpx` 和 `python-dotenv`，无多余依赖且未误提交 `.env`？

### 2.2 任务 3.2（零冲突文件分工预告，待 3.1 合入后同时启动）
- **角色 A**：分支 `feat/github-diff-fetcher`，仅新增 `backend/app/services/github_reader.py`，实现 `parse_pr_url(pr_url: str) -> PRTarget` 与 `fetch_pr_files(target: PRTarget) -> list[ChangedFile]`。
- **角色 B**：分支 `feat/github-comment-writer`，仅新增 `backend/app/services/github_writer.py`，实现 `format_review_markdown(result: ReviewResult) -> str` 与 `post_pr_comment(target: PRTarget, body: str) -> str`（返回评论 `html_url`）。
- **零冲突约定**：任务 3.2 期间双方均暂不修改 `backend/app/main.py`，各自用模块内本地测试验证，任务 4 再统一接入路由。

## 3. 已定稿接口契约（持续更新）

### 3.1 健康检查接口（任务 2 定稿）
- **Endpoint**：`GET /health`
- **Status Code**：`200 OK`
- **Response JSON**：`{"status": "ok", "service": "pr-pilot"}`

### 3.2 核心数据模型（Pydantic v2，位于 `backend/app/schemas/review.py`）
- **`PRTarget`**：解析后的 PR 目标
  - `owner: str`（仓库拥有者）
  - `repo: str`（仓库名）
  - `pr_number: int`（`>= 1`）
- **`ChangedFile`**：单个变更文件及其 Diff
  - `filename: str`（文件相对路径）
  - `status: str`（`added` / `modified` / `removed` / `renamed`）
  - `additions: int`（`>= 0`）
  - `deletions: int`（`>= 0`）
  - `patch: str = ""`（Diff 片段，二进制或过大文件可能为空）
- **`ReviewIssue`**：单条 AI 审查问题
  - `file: str`（问题文件路径）
  - `line: int`（问题行号，`>= 1`）
  - `severity: Literal["high", "medium", "low"]`
  - `category: Literal["bug", "security", "performance", "style"]`
  - `title: str`（`1~120` 字简短标题）
  - `description: str`（问题原因说明）
  - `suggestion: str`（可执行修复建议）
- **`ReviewResult`**：整份 PR 审查结果
  - `pr_url: str`
  - `summary: str`
  - `issues: list[ReviewIssue]`（默认空列表 `[]`）
