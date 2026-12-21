"""Provided smoke tests for tool metadata and local fixture loading."""

import pytest

from agentrunlite.tools.asset import AssetTool
from agentrunlite.tools.base import BaseTool, ToolSideEffect
from agentrunlite.tools.manual import ManualTool
from agentrunlite.tools.work_order import MockWorkOrderTool


@pytest.mark.parametrize(
    ("tool", "name", "side_effect"),
    [
        (AssetTool(), "get_asset_info", ToolSideEffect.READ_ONLY),
        (ManualTool(), "retrieve_manual_section", ToolSideEffect.READ_ONLY),
        (MockWorkOrderTool(), "create_mock_work_order", ToolSideEffect.WRITE),
    ],
)
def test_tool_metadata(tool: BaseTool, name: str, side_effect: ToolSideEffect) -> None:
    assert tool.name == name
    assert tool.side_effect == side_effect
    assert tool.description.strip()
    assert tool.timeout_seconds > 0
    assert tool.input_model is not None
    assert tool.output_model is not None
