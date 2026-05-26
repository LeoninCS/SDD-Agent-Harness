# SDD-Agent-Harness 产品规格

## 定位

SDD-Agent-Harness 是一个本地多 Agent 工作流编排工具。它基于 Spec 文档、Skill 和知识库驱动 AI 开发节点，并为每个节点提供独立模型配置和检测限制机制。

## 用户

- 使用 VS Code 的个人开发者和小团队。
- 用 Markdown 管理需求、方案和验收标准的开发者。
- 希望 AI Agent 参与实现、审查、测试和报告回写的工程团队。

## 核心问题

- Agent 分工、节点依赖和失败路由缺少稳定编排。
- Agent 输出和 Spec 文档、Skill、知识库、项目事实之间缺少校验。
- 不同节点需要不同模型能力，统一模型调用会增加成本。
- 代码改动、命令执行、审查结论和测试结果缺少统一证据链。

## 产品原则

- 多 Agent 工作流编排是核心。
- 每个节点显式声明 Agent、依赖、模型、检测限制和路由。
- 每个质量结论都能追溯到证据。
- 每个失败都给出下一步路由。
- 高风险文件写入和命令执行需要用户确认。

## 默认 Pipeline

| Stage | 用户价值 | 主要产物 |
|---|---|---|
| Spec | 把任务转成规格和验收标准 | `spec.md` |
| Plan | 把规格转成方案、文件范围和测试策略 | `plan.md` |
| Build | 执行代码修改并保存实现摘要 | Git diff、`build-summary.md` |
| Verify | 检查、审查和测试代码改动 | `verify-report.md` |
| Report | 回写可追溯执行报告 | `execution-report.md` |

## 用户可见能力

| 能力 | 用户看到什么 |
|---|---|
| 节点依赖 | 当前节点使用的 Spec 文档、Skill、知识库和 Git facts |
| 模型配置 | 当前节点模型档位、Token、成本和重试次数 |
| 检测限制 | checks、commands、limits 的结果和失败原因 |
| 证据 | 日志、diff、命令输出、测试结果和审核记录 |
| 门禁 | 下一步路由：通过、重试、回 Build、等待确认、停止 |

## MVP 范围

- VS Code 插件入口和运行台。
- `.sdd` 任务目录和运行目录。
- 默认 Pipeline：Spec、Plan、Build、Verify、Report。
- 节点级 Agent、依赖、模型和检测限制配置。
- 内置检测：schema、document、skill、fact、diff-scope、command、test、requirements。
- Verify 到 Build 的修复循环。
- `execution-report.md` 回写。

## 验收标准

- 用户可以创建 `.sdd/tasks/<task-id>/task.md` 并启动一次运行。
- 每个节点可以声明 Spec 文档、Skill、知识库和 Git facts 依赖。
- 每个节点可以配置独立模型档位、预算和重试策略。
- 每个节点可以生成 `constraints`、`harnesses` 和 `gates` 运行产物。
- Build 可以修改源码或生成补丁。
- Verify 可以运行配置命令、保存日志并生成审核结果。
- Gate 可以在必要检查失败时路由回 Build。
- Report 可以生成可追溯的 `execution-report.md`。

## 参考文档

- [核心设计](harness-design.md)
- [技术设计](technical-design.md)
