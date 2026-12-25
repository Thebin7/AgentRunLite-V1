# 01｜让工具在接收参数时发现错误

[本周首页](README.md) · [下一篇 · 工具契约](02-tool-contracts.md)

**读完要能回答**　调用方传了 `"2"`、纯空白或多余字段，程序分别会怎样处理？哪条规则由你决定，哪条来自 Pydantic 的默认行为？

## 1. 读懂仓库里的类型标注

把下面示例放进同一个临时 Python 文件里，按顺序逐段添加并运行。每次运行前先预测结果。

```python
def describe_count(count: int) -> str:
    return f"{count} 条记录"

print(describe_count("两"))
```

`count: int` 表达期望的参数类型，`-> str` 表达返回类型。上面的函数仍能把字符串插入结果。收到来自 JSON 的参数时，需要代码实际检查它们。

| 仓库中会遇到的写法 | 阅读方法 |
|---|---|
| `dict[str, Any]` | 键是字符串，值尚未约束，常见于刚读出的 JSON |
| `list[ManualSection]` | 列表中每个元素都应符合片段模型 |
| `Path \| None = None` | 可传路径，也可不传。这里的默认值允许省略参数 |
| `Literal["normal", "warning", "critical"]` | 只允许列出的三个取值 |
| `payload.asset_id` 和 `raw["asset_id"]` | 前者读取对象属性，后者按键访问字典 |

## 2. 先做一次对照实验

用“分页查询”练习校验，三个正式工具的模型留给你自己设计。两个模型接收相同的数据。请先预测每次调用能否成功，再看输出。

```python
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class LoosePage(BaseModel):
    label: str = Field(min_length=1)
    size: int = Field(default=1, ge=1, le=3)


class CheckedPage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    label: str = Field(min_length=1, max_length=12)
    size: int = Field(default=1, ge=1, le=3)


samples = [
    {"label": "  振动  "},
    {"label": "   "},
    {"label": "振动", "size": "2"},
    {"label": "振动", "size": 4},
    {"label": "振动", "debug": True},
]

for model in (LoosePage, CheckedPage):
    for raw in samples:
        try:
            result = model.model_validate(raw)
            print(model.__name__, raw, "=>", result.model_dump())
        except ValidationError as exc:
            print(model.__name__, raw, "=>", [
                (error["loc"], error["type"]) for error in exc.errors()
            ])
```

观察四件事。

1. **空白与空串。** 三个空格有长度。先去除首尾空白再检查最小长度，才能拒绝纯空白字符串。上面的配置会影响该模型的字符串字段。
2. **未声明的字段。** 比较 `debug` 在两组输出里的去向。工具输入采用 `extra="forbid"`，让拼错或多传的字段尽早暴露。
3. **数值转换。** 看看字符串 `"2"` 进入模型后是否还带引号。在临时文件里仅给 `CheckedPage.size` 的 `Field(...)` 增加 `strict=True`，再试一次。控制额外字段和控制类型转换是两个独立决策。
4. **省略与越界。** `default=1` 决定省略时的值，`ge=1` 和 `le=3` 包含端点。再试试缺少 `label` 的输入，观察错误位置 `loc`。

若只有某个字段需要特殊处理，可以把检查写入该字段的 `@field_validator`。例如，某种标签禁止换行。这里的校验器接收已经完成基础校验的字符串。

```python
from pydantic import BaseModel, field_validator


class SingleLineLabel(BaseModel):
    label: str

    @field_validator("label")
    @classmethod
    def reject_newlines(cls, value: str) -> str:
        if "\n" in value or "\r" in value:
            raise ValueError("label must fit on one line")
        return value


print(SingleLineLabel(label="电机").label)
```

## 3. 区分数据、模型与说明书

继续在定义过 `CheckedPage` 和 `SingleLineLabel` 的环境里运行。

```python
page = CheckedPage.model_validate({"label": "  电机  "})
print(page.label)
print(page.model_dump())
print(CheckedPage.model_json_schema())
print(SingleLineLabel.model_json_schema())
```

| 方法 | 本周用法 |
|---|---|
| `model_validate(raw)` | 把一次调用的输入交给模型，获得校验后的对象或异常 |
| `model_dump()` | 把对象转成字典，方便比较字段和查看返回值 |
| `model_json_schema()` | 导出结构说明，查看必填字段、长度、数值范围和额外字段策略 |

在输出中找 `required`、`minimum`、`maximum` 和 `additionalProperties`。再问自己，单看导出的结构能否知道换行会被拒绝？自定义校验逻辑并不都会自动写入 JSON Schema。实际输入仍要运行验证。

## 4. 输出中嵌套多个对象

```python
from pydantic import BaseModel


class Reading(BaseModel):
    channel: str
    value: float


class Snapshot(BaseModel):
    readings: list[Reading]


snapshot = Snapshot.model_validate(
    {"readings": [{"channel": "A", "value": 25.5}]}
)
print(snapshot.readings[0].channel)
print(snapshot.model_dump())
```

把 `value` 换成无法解析为数字的字符串，查看错误位置是否包含列表索引。手册检索需要类似的结构，你还要考虑没有命中任何片段时怎样返回。

## 5. 合上示例

完成 [练习 A](exercises.md#练习-a-报警输入)。如果卡住，先判断自己缺的是字段声明、字符串清理、范围校验还是异常处理，只回看相应段落。

下一步读 [02 · 工具契约](02-tool-contracts.md)，看一份字典怎样穿过 `run()`。
