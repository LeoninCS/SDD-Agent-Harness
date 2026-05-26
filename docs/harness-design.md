# SDD-Agent-Harness 核心设计

## 核心定义

SDD-Agent-Harness 的核心是多 Agent 工作流编排。

每个节点都由四类配置组成：

- Agent：谁来执行。
- Dependencies：依赖哪些 Spec 文档、Skill、知识库和工作区事实。
- Model：使用哪个模型档位、预算和重试策略。
- Harness：执行哪些检测、限制和门禁。

## 核心对象

```text
Run
└─ Pipeline
   └─ Stage
      ├─ Agent
      ├─ Dependencies
      ├─ ModelProfile
      └─ HarnessJob
         ├─ ContextPack
         ├─ Artifacts
         ├─ Checks
         ├─ Evidence
         └─ GateDecision
```

| 对象 | 说明 |
|---|---|
| `Pipeline` | 多 Agent 工作流模板 |
| `Stage` | 工作流节点，例如 `spec`、`plan`、`build` |
| `Dependencies` | 节点依赖的 Spec 文档、Skill、知识库、Git facts |
| `ModelProfile` | 节点模型、Token 预算、成本上限和重试策略 |
| `HarnessJob` | 节点工程机制，负责检测、证据和门禁 |
| `Evidence` | 支撑检查结论和门禁决策的证据 |
| `GateDecision` | 节点通过、重试、回退、等待确认或停止 |

## 节点生命周期

```text
resolve dependencies
build context
select model
run agent
write artifacts
run checks and limits
collect evidence
make gate decision
route next stage
```

## 节点依赖

节点依赖决定 Agent 能看到什么。

| 来源 | 示例 |
|---|---|
| Spec 文档 | `task.md`、`spec.md`、`plan.md`、`build-summary.md` |
| Skill | `.skills/react-ui/SKILL.md`、`.skills/code-review/SKILL.md` |
| 知识库 | 项目架构文档、组件规范、历史决策、接口约定 |
| 工作区事实 | Git diff、文件路径、测试输出、命令日志 |

## 检测限制

Harness 负责把节点输出约束在工程边界内。

| 类型 | 示例 |
|---|---|
| Checks | `schema`、`document`、`skill`、`fact`、`diff-scope`、`requirements` |
| Commands | `npm run lint`、`npm test`、`go test ./...` |
| Limits | 最大变更文件数、预算上限、命令权限、写入范围 |
| Gate | `passed`、`retry-current`、`rollback-to-build`、`wait-for-user` |

## 默认 Pipeline

```text
Spec -> Plan -> Build -> Verify -> Report
                 ^        |
                 |--------|
```

| Stage | 作用 |
|---|---|
| `spec` | 生成规格和验收标准 |
| `plan` | 生成方案、文件范围和测试策略 |
| `build` | 修改代码或生成补丁 |
| `verify` | 审查、测试和失败归因 |
| `report` | 回写执行报告 |

## 设计结论

SDD-Agent-Harness 用多 Agent Pipeline 组织开发过程，用节点依赖控制上下文，用节点模型控制成本，用 Harness 检测限制控制质量和风险。
