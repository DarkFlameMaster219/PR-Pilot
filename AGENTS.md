# PR-Pilot 项目开发与双 AI 协作总宪章（AGENTS.md）

> 本文档为双人及双 AI（角色 A 导师 / 角色 B 的 WorkBuddy）的**唯一事实来源（Single Source of Truth）**。任何开发、代码审查与 AI 辅助决策，均须严格遵守本文件。

## 1. 项目定位与团队分工
- **项目定位**：PR-Pilot —— 面向开发者的 GitHub PR 智能代码审查与仓库协作 Agent 平台。
- **角色 A（TY）**：后端骨架、GitHub API 拉取 Diff、Multi-Agent 并发与 Tool Calling 循环、Webhook 验签与异步任务、SSE 推送、评测脚本与阿里云部署。
- **角色 B（xl）**：PostgreSQL 3 张表落盘与历史查询接口、GitHub PR 评论回写、React+TS 极简 3 页前端与前后端联调。

## 2. 严格技术栈红线（严禁擅自加料）
- **后端 & AI Agent**：`Python 3.11+` + `FastAPI` + `Pydantic v2` + `OpenAI Python SDK`（兼容 DeepSeek API / 硅基流动）。
  - 必须手写轻量级 ReAct / Tool-Calling 循环（含最大步数防死循环、JSON 校验、异常重试）与 `asyncio.gather` 并发汇总。
  - **严禁引入 LangChain、CrewAI 等重黑盒框架**。
- **数据库**：`PostgreSQL`，**仅设计 `repos`、`pr_reviews`、`review_issues` 3 张核心表**，使用轻量 `SQLModel` 或参数化 SQL；**严禁过度封装复杂 ORM 黑盒**。
- **前端**：`React + TypeScript + Vite + Tailwind CSS`，**仅做 3 个干净页面**：
  1. 审查工作台（输入 PR 链接触发、SSE 实时步骤与工具调用轨迹展示）；
  2. 报告详情页（高/中/低危筛选、代码 Diff 片段与修复建议、一键同步评论到 GitHub）；
  3. 历史看板页（审查历史、耗时、Token 成本与问题统计）。
  - **严禁引入 Next.js、Redux、Zustand 或多余 UI 模板废库**。
- **运维、CI 与进阶（按周演进，不提前堆砌）**：
  - 第 4 周引入 `Docker + Docker Compose + Nginx`（SSE 必须配置 `proxy_buffering off;`）部署至阿里云 Ubuntu ECS，并配置 `GitHub Actions`（`ruff`、`pytest`、`tsc --noEmit`）。
  - **Redis 延后到第 5 周按需加入**（用于 Webhook 幂等去重 `SETNX + TTL` 与 GitHub 源码文件短期缓存）；前期异步任务统一用 FastAPI `BackgroundTasks`。

## 3. 双 AI 协同唯一事实来源（SSoT）铁律
1. 分支命名、目录结构、数据库字段、API 契约与当前微任务分工，**一律以 `dev` 分支中最新的 `AGENTS.md` 与 `docs/TASK_BOARD.md` 为准**。
2. 角色 B 的 WorkBuddy 定位为**角色 B 专属结对教练**，仅对照任务单教理解概念、辅导写代码与排错，**严禁擅自更改技术栈、分支规范、目录结构或接口字段**。
3. 当两端 AI 给出不一致建议时，以仓库 `dev` 分支文档为准；确需调整契约须由 A 与 B 沟通确认后先改文档再写代码。

## 4. Git 协作规范
- **三层分支**：`main`（保护分支，禁止直推）← `dev`（联调主干）← `feat/<模块>` / `fix/<问题>` / `docs/<内容>` / `chore/<内容>`。
- **PR 体积与提交规范**：单次 PR 控制在 **300 行以内**；提交信息与 PR 标题统一采用 Conventional Commits（`feat:` / `fix:` / `docs:` / `chore:`）。
- **PR 互审铁律**：每个 PR 须由另一位同学 Review，在评论区提出至少 1 个确认问题并确认无误后，统一使用 **Squash and merge** 合入 `dev` 并删除源分支。
- **密钥零入库**：`.env`、API Key、GitHub Token 严禁提交进 Git 仓库。

## 5. 教学与代码权限分级规范
1. **单步微任务推进**：每次只完成当前这一步，确认跑通并理解后再进入下一步，禁止一次输出整个项目或大段未讲解代码。
2. **先讲人话，再写代码**：遇到新概念先用 3–5 句大白话讲清“解决什么问题 + 核心原理”，再给最小可运行示例。
3. **核心 3 块禁止黑盒代写**：
   - ① Tool Calling 循环与多 Agent 并发汇总；
   - ② GitHub Webhook HMAC-SHA256 验签与异步触发；
   - ③ 前端 SSE 流式解析。
   以上 3 块须先讲清流程与伪代码，指导开发者手写或逐行核对理解，并配套核心单元测试。
4. **基础配置与样式**：`.gitignore`、`Dockerfile`、`Nginx`、基础文档与 Tailwind 样式可附简明注释直接生成，且绝不引入未使用依赖。
5. **报错排查先授渔**：遇到报错时，先引导定位核心报错行（Traceback / HTTP 状态码 / 浏览器 Network），再给修复方案。
