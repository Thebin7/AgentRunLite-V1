"""Student tests for MockWorkOrderTool."""

import pytest


@pytest.mark.skip(reason="TODO-STUDENT：完成模拟工单工具与测试后移除此标记")
def test_work_order_tool_student_exercises() -> None:
    # TODO-STUDENT：分别实现并命名以下测试：
    # 1. 正常创建后工单号为 WO-0001，status=pending_review，asset_id 不变；
    # 2. 空白摘要或候选原因触发 ValidationError；
    # 3. 额外字段被拒绝；
    # 4. 同一实例连续创建两张工单，编号不同；
    # 5. 说明为什么两个工具实例之间不能比较内存工单总数。
    raise NotImplementedError
