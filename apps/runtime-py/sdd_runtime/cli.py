import argparse
import sys
from pydantic import ValidationError

from sdd_runtime.config import load_config


def build_parser() -> argparse.ArgumentParser:
    """创建 runtime CLI 解析器。"""

    parser = argparse.ArgumentParser(prog="sdd")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Start an SDD workflow run for a task")
    run_parser.add_argument("--task", required=True, help="Task id, for example TASK-001")

    return parser


def run(task_id: str) -> int:
    """当前 MVP 的 run 命令：读取配置并打印 pipeline。"""

    try:
        config = load_config()
    except ValidationError as error:
        print("Invalid .sdd/config.yaml", file=sys.stderr)
        print(error, file=sys.stderr)
        return 1

    print(f"SDD run started: {task_id}")
    print(f"Loaded workflow: {' -> '.join(config.workflow.stages)}")
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "run":
        return run(args.task)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

