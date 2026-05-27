from typing import TypedDict


class RunState(TypedDict, total=False):
    """LangGraph 节点之间传递的运行状态。"""

    task_id: str
    workflow_stages: list[str]
    current_stage: str
    artifacts: dict[str, str]
    checks: dict[str, str]
    gate_decision: str

