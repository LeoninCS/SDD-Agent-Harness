from __future__ import annotations

from collections.abc import Callable

from sdd_runtime.graph.state import RunState


GraphNode = Callable[[RunState], RunState]


def placeholder_node(stage_id: str) -> GraphNode:
    """创建一个占位 Agent 节点，后续替换为 LangGraph 节点实现。"""

    def run(state: RunState) -> RunState:
        artifacts = dict(state.get("artifacts", {}))
        artifacts[stage_id] = f"{stage_id} completed"

        return {
            **state,
            "current_stage": stage_id,
            "artifacts": artifacts,
        }

    return run
