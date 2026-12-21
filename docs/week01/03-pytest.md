# 03：pytest——先写行为预期，再写实现

## 1. 三类最低测试

每个工具至少覆盖：

| 类型 | 要回答的问题 |
|---|---|
| 正常测试 | 合法输入是否得到约定输出 |
| 输入异常 | 缺字段、空字符串、越界、额外字段是否被拒绝 |
| 业务异常 | 设备不存在、没有检索结果等业务分支是否符合约定 |

边界值也很重要。例如 `top_k` 限定为 1～3，就应测试 1、3、0、4，而不是只测试 2。

## 2. 基本结构

```python
import pytest
from pydantic import ValidationError


def test_valid_input():
    result = some_function("AC-001")
    assert result.asset_id == "AC-001"


def test_blank_input_is_rejected():
    with pytest.raises(ValidationError):
        some_function("   ")
```

测试断言应针对公开行为，不要无意义地断言私有变量或仅检查“没有报错”。

## 3. 参数化减少重复

```python
@pytest.mark.parametrize("top_k", [0, 4, -1])
def test_invalid_top_k(top_k):
    with pytest.raises(ValidationError):
        make_input(top_k=top_k)
```

参数化适合相同行为的不同输入，不要为了少写几行而把多个无关行为塞进一个超长测试。

## 4. 测试数据与独立性

- 使用 `data/` 中固定的模拟数据，不依赖真实设备或外部 API；
- 写工具测试应为每个测试创建独立实例，避免工单 ID 受执行顺序影响；
- 不用真实当前时间、随机数或网络结果作为不稳定的测试预期；
- 测试失败时先判断是实现错误还是预期错误，不要为了变绿随意修改标准答案。

## 5. 练习

为温度示例补充：

1. 60℃ 和 80℃ 两个边界测试；
2. `temperature_celsius=201` 的输入异常测试；
3. 额外字段 `unit="C"` 被拒绝的测试。

然后为三个正式工具分别写出测试清单，再开始实现。学生测试文件初始带有 `skip`，完成相应测试后移除标记。
