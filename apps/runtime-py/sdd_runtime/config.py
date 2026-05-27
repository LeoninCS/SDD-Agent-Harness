from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, ConfigDict, Field


class ModelProfile(BaseModel):
    """一个模型档位，比如 balanced、code、review。"""

    name: str = Field(min_length=1)
    temperature: float = Field(ge=0, le=2)
    max_input_tokens: int = Field(alias="maxInputTokens", gt=0)
    max_output_tokens: int = Field(alias="maxOutputTokens", gt=0)
    max_cost_usd: float = Field(alias="maxCostUsd", gt=0)

    model_config = ConfigDict(populate_by_name=True)


class WorkflowConfig(BaseModel):
    """工作流类型和节点执行顺序。"""

    type: str = Field(pattern="^sdd-agent-harness$")
    stages: list[str] = Field(min_length=1)


class ModelConfig(BaseModel):
    """模型供应商、默认档位和可选档位表。"""

    provider: str = Field(min_length=1)
    default_profile: str = Field(alias="defaultProfile", min_length=1)
    profiles: dict[str, ModelProfile] = Field(min_length=1)

    model_config = ConfigDict(populate_by_name=True)


class NodeConfig(BaseModel):
    """一个节点的最小配置：由哪个 agent 执行，使用哪个模型档位。"""

    agent: str = Field(min_length=1)
    model: str = Field(min_length=1)


class SddConfig(BaseModel):
    """.sdd/config.yaml 的完整结构。"""

    version: int = Field(ge=1)
    workflow: WorkflowConfig
    model: ModelConfig
    nodes: dict[str, NodeConfig] = Field(min_length=1)


def load_config(cwd: Path | None = None) -> SddConfig:
    """读取并校验项目根目录下的 .sdd/config.yaml。"""

    root = cwd or Path.cwd()
    config_path = root / ".sdd" / "config.yaml"

    with config_path.open("r", encoding="utf-8") as file:
        raw_config: Any = yaml.safe_load(file)

    return SddConfig.model_validate(raw_config)
