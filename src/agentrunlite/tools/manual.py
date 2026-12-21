"""Week 01 student exercise: retrieve mock manual sections."""

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict

from agentrunlite.tools.base import BaseTool, ToolSideEffect

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class RetrieveManualSectionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 query 和 top_k；query 去空白且非空，top_k 默认 1、范围 1～3。
    pass


class ManualSection(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 section_id、title、content、source。
    pass


class RetrieveManualSectionOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 sections，类型为 list[ManualSection]。
    pass


class ManualTool(BaseTool):
    name = "retrieve_manual_section"
    description = "从模拟空压机手册中检索相关片段；无匹配时返回空列表。"
    side_effect = ToolSideEffect.READ_ONLY
    input_model = RetrieveManualSectionInput
    output_model = RetrieveManualSectionOutput

    def __init__(self, data_path: Path | None = None) -> None:
        self.data_path = data_path or PROJECT_ROOT / "data" / "manual_sections.json"
        self._sections: list[dict[str, Any]] = json.loads(
            self.data_path.read_text(encoding="utf-8")
        )

    def _run(self, payload: RetrieveManualSectionInput) -> RetrieveManualSectionOutput:
        # TODO-STUDENT: 用简单关键词包含或词频评分检索 self._sections。
        # 按分数降序截取 top_k；无结果返回空列表。本周不使用 LLM 或向量数据库。
        raise NotImplementedError("完成检索模型、排序逻辑和测试后移除此行")
