"""Week 01 student exercise: create an in-memory mock work order."""

from pydantic import BaseModel, ConfigDict

from agentrunlite.tools.base import BaseTool, ToolSideEffect


class CreateMockWorkOrderInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 asset_id、alarm_summary、candidate_cause，并设置非空与长度约束。
    pass


class CreateMockWorkOrderOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # TODO-STUDENT: 定义 work_order_id、asset_id、status；status 固定为 pending_review。
    pass


class MockWorkOrderTool(BaseTool):
    name = "create_mock_work_order"
    description = "创建仅保存在当前进程内存中的模拟维修工单，不连接真实业务系统。"
    side_effect = ToolSideEffect.WRITE
    timeout_seconds = 3.0
    input_model = CreateMockWorkOrderInput
    output_model = CreateMockWorkOrderOutput

    def __init__(self) -> None:
        self._orders: list[CreateMockWorkOrderOutput] = []
        self._next_id = 1

    def _run(self, payload: CreateMockWorkOrderInput) -> CreateMockWorkOrderOutput:
        # TODO-STUDENT: 生成 WO-0001、WO-0002 等工单并保存到 self._orders。
        # 注意：此处只是练习写入语义，可靠幂等和崩溃恢复将在第 7 周实现。
        raise NotImplementedError("完成工单模型、创建逻辑和测试后移除此行")
