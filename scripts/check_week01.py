"""Run baseline checks without completing student exercises."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "pyproject.toml",
    "data/devices.json",
    "data/manual_sections.json",
    "src/agentrunlite/tools/base.py",
    "src/agentrunlite/tools/asset.py",
    "src/agentrunlite/tools/manual.py",
    "src/agentrunlite/tools/work_order.py",
    "docs/week01/exercises.md",
]


def main() -> int:
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).is_file()]
    if missing:
        print("缺少文件：", *missing, sep="\n- ")
        return 1

    for json_path in [ROOT / "data/devices.json", ROOT / "data/manual_sections.json"]:
        json.loads(json_path.read_text(encoding="utf-8"))

    command = [
        sys.executable,
        "-m",
        "pytest",
        "tests/week01/test_example_temperature.py",
        "tests/week01/test_tool_contract.py",
    ]
    completed = subprocess.run(command, cwd=ROOT, check=False)
    if completed.returncode != 0:
        return completed.returncode

    student_tests = list((ROOT / "tests/week01").glob("test_*_tool.py"))
    remaining = sum("TODO-STUDENT" in path.read_text(encoding="utf-8") for path in student_tests)
    print("\n基础骨架检查通过。")
    if remaining:
        print(f"仍有 {remaining} 个学生测试文件等待完成；当前 skipped 是刻意保留的练习。")
    else:
        print("学生测试占位已全部处理，请继续运行 python -m pytest tests/week01。")
    print("下一步：完成 docs/week01/exercises.md，不要用 AI 一次性补完核心练习。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
