"""Week 01 student exercise: query a simulated asset."""

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict

from agentrunlite.common.errors import ToolNotFoundError
from agentrunlite.tools.base import BaseTool, ToolSideEffect

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class GetAssetInfoInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 asset_id，并添加去空白、非空和长度约束。
    pass


class GetAssetInfoOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 asset_id、model、asset_type、location、status。
    pass


class AssetTool(BaseTool):
    name = "get_asset_info"
    description = "查询模拟设备的基础信息；设备不存在时返回明确的业务错误。"
    side_effect = ToolSideEffect.READ_ONLY
    input_model = GetAssetInfoInput
    output_model = GetAssetInfoOutput

    def __init__(self, data_path: Path | None = None) -> None:
        self.data_path = data_path or PROJECT_ROOT / "data" / "devices.json"
        self._assets: dict[str, dict[str, Any]] = {}
        for asset in json.loads(self.data_path.read_text(encoding="utf-8")):
            self._assets[asset["asset_id"]] = asset

    def _run(self, payload: GetAssetInfoInput) -> GetAssetInfoOutput:
        # TODO-STUDENT: 查询 self._assets；不存在时抛出 ToolNotFoundError。
        # 不要返回字段全为空的“成功”结果。
        raise NotImplementedError("完成 GetAssetInfoInput/Output 和查询逻辑后移除此行")
