# 03｜让测试说明哪里出了错

[本周首页](README.md) · [上一篇 · 工具契约](02-tool-contracts.md) · [下一步 · 练习清单](exercises.md)

## 1. 第一次写测试，照这三个动作做

pytest 会在本项目的 `test_*.py` 文件里收集以 `test_` 开头的测试函数。每条测试尽量讲清一个行为。下面用温度例子演示结构。这个场景已经有测试，阅读即可，无需再抄入仓库。

```python
from agentrunlite.tools.example_temperature import (
    TemperatureCheckInput,
    classify_temperature,
)


def test_warning_begins_at_60():
    payload = TemperatureCheckInput(temperature_celsius=60)  # 准备
    result = classify_temperature(payload)                  # 调用
    assert result.status == "warning"                       # 核对
```

第一次写设备测试时可以导入 `from agentrunlite.tools.asset import AssetTool`。先准备一份合法字典，执行工具的 `run()`，再根据 [devices.json](../../data/devices.json) 逐项比较返回字段。不要调用被测函数来计算预期值。

把原文件里的 `@pytest.mark.skip(...)` 和对应的占位函数一起替换成你自己的测试。只删装饰器会执行原来的 `raise NotImplementedError`，只在它后面追加新函数会留下跳过项。

在仓库根目录运行，先确认 pytest 找到了你的函数。

```powershell
python -m pytest tests/week01/test_asset_tool.py --collect-only -q
python -m pytest tests/week01/test_asset_tool.py -vv
```

## 2. 如何确认异常发生在预期的位置

```python
import pytest
from pydantic import ValidationError

from agentrunlite.tools.example_temperature import TemperatureCheckInput


def test_invalid_temperature_is_rejected():
    with pytest.raises(ValidationError) as caught:
        TemperatureCheckInput(temperature_celsius=201)

    assert caught.value.errors()[0]["loc"] == ("temperature_celsius",)
```

把可能抛错的那次调用放进 `with`，其余准备工作放在外面。上面额外检查了错误来自哪个字段。用 `pytest.raises(Exception)` 会把导入、属性访问等意外错误也算成成功。

**一种容易误判的情况**　输入模型还没声明任何字段时，`extra="forbid"` 可能把合法字段也拒绝掉。此时“多传一个字段会报错”的测试也能通过。先跑通正常输入，再只改变一个字段。必要时查看 `errors()` 中的 `loc` 和 `type`，确认实际失败原因。

## 3. 什么时候用参数化

当测试的动作和检查方法相同，只有输入与期望值不同，可以用 `pytest.mark.parametrize`。这段示例演示已有的两个分类边界。

```python
import pytest

from agentrunlite.tools.example_temperature import (
    TemperatureCheckInput,
    classify_temperature,
)


@pytest.mark.parametrize(
    ("temperature", "expected"),
    [(59.9, "normal"), (60, "warning")],
)
def test_warning_boundary(temperature, expected):
    payload = TemperatureCheckInput(temperature_celsius=temperature)
    assert classify_temperature(payload).status == expected
```

pytest 会把每组参数当成一个独立用例。你可以直接在 [已有参数表](../../tests/week01/test_example_temperature.py) 中补上两个缺少的端点。无须再建一个重复的测试函数。

## 4. 从一条失败信息开始排查

| 看到了什么 | 先检查什么 |
|---|---|
| `ERROR collecting` 或 `ModuleNotFoundError` | 确认当前位置、当前解释器、依赖与导入。可以用 `python -m pip show pydantic pytest` 核对环境 |
| `SKIPPED` | 查看 `-ra` 输出，确认自己是否仍在运行占位测试 |
| `ValidationError` | 看失败字段和原因，是缺少字段、未知字段、空白还是越界？检查错误来自输入还是输出 |
| `NotImplementedError` | 从回溯找到抛错文件，区分测试占位和工具的未实现逻辑 |
| `DID NOT RAISE` | 用例期待异常，但实际调用正常结束。核对输入、转换规则与该工具的业务约定 |
| `AssertionError` | 对比预期值和实际值，回到先前写好的规则，判断该修实现还是修预期 |

## 5. 写工具要测试调用之间的关系

读工具的每次结果通常可以单独核对。写工具还要检查上一次调用对下一次调用的影响。

- 在同一个测试里复用一个实例，依次尝试成功、失败、再次成功。通过返回的工单号检查中间的失败有没有消耗编号。
- 另一个测试创建全新实例，验证它的第一次成功调用不依赖其他测试的运行顺序。
- 尽量通过公开行为断言。若只检查私有变量 `_orders` 的长度，即使返回的工单号错误，也可能发现不了。

## 6. 每个工具的收尾动作

先单跑刚写的测试，再执行整个目录。学习途中，尚未开始的工具保留跳过是正常的。最终验收时三个工具都应实际运行。

```powershell
python -m pytest tests/week01/test_example_temperature.py -vv
python -m pytest tests/week01 -vv -ra
```

完成 [练习 B](exercises.md#练习-b-温度端点)，再回到那条失败的 [设备查询测试](exercises.md#练习-c-设备查询)。
