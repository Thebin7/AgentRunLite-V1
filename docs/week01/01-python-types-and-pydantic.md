# 01：Python 类型与 Pydantic

## 1. 为什么普通字典不够

下面的代码能运行，但调用者很难知道必须传什么：

```python
def get_asset_info(payload: dict):
    return payload["asset_id"]
```

可能出现的问题包括：字段缺失、字段拼错、数字被传成字符串、额外字段被静默忽略，以及错误直到业务流程运行到一半才暴露。Agent 工具由模型间接调用，因此输入边界更应该尽早校验。

Pydantic 的作用是把“约定”写成可执行代码：

```python
from pydantic import BaseModel, ConfigDict, Field

class GetAssetInfoInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(min_length=3, max_length=32, examples=["AC-001"])
```

校验示例：

```python
payload = GetAssetInfoInput.model_validate({"asset_id": "AC-001"})
print(payload.asset_id)

GetAssetInfoInput.model_validate({"asset_id": "AC-001", "unexpected": 1})
# 因 extra="forbid" 而抛出 ValidationError
```

`extra="forbid"` 会拒绝未声明字段，适合工具输入：模型多传字段时尽早报错，而不是让系统猜测其含义。输出模型也可以使用同样约束，防止内部字段被意外暴露。

## 2. 常用字段与约束

```python
from pydantic import BaseModel, Field

class RetrieveInput(BaseModel):
    query: str = Field(min_length=1, max_length=200)
    top_k: int = Field(default=1, ge=1, le=3)
    include_archived: bool = False
```

需要区分：

- `default=1`：调用方可以省略；
- `...` 或不写默认值：必须提供；
- `ge`／`le`：数值上下界；
- `min_length`／`max_length`：字符串或集合长度限制；
- 类型转换不代表可以放松业务校验，例如空字符串仍需要专门处理。

建议字符串先去除首尾空白，再检查是否为空。可以使用 `field_validator`：

```python
from pydantic import BaseModel, field_validator

class QueryInput(BaseModel):
    query: str

    @field_validator("query")
    @classmethod
    def query_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("query must not be blank")
        return value
```

## 3. 嵌套模型与输出边界

```python
class ManualSection(BaseModel):
    section_id: str
    title: str
    content: str
    source: str

class RetrieveOutput(BaseModel):
    sections: list[ManualSection]
```

嵌套模型让返回结构可复用、可生成 JSON Schema，也方便后续 Agent Loop 将结果转成结构化消息。

```python
schema = RetrieveInput.model_json_schema()
print(schema)
```

后续真实模型工具调用通常需要名称、说明和 JSON Schema。本周先理解 Schema 的来源，不提前实现模型接入。

## 4. dataclass 与 Pydantic 怎么选

- 普通内部值对象、简单教学代码：`dataclass` 足够；
- API 边界、模型输出、工具输入输出、外部 JSON：优先 Pydantic；
- 不要把所有类都无差别改成 Pydantic，核心原则是“边界校验”。

## 5. 小练习

在不看答案的情况下完成：

1. 定义 `AlarmInput`，包含 `asset_id: str`、`temperature_celsius: float`；
2. 温度合理范围限定为 `-50` 到 `200`；
3. `asset_id` 去除首尾空白，空字符串报错；
4. 额外字段必须被拒绝；
5. 分别构造一个合法输入、一个超温输入、一个额外字段输入并捕获 `ValidationError`；
6. 调用 `model_json_schema()`，找出温度和 `asset_id` 的约束体现在哪里。

完成后查看 `example_temperature.py` 的组织方式，但不要直接复制为正式设备工具。
