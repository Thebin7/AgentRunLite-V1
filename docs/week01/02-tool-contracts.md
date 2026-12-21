# 02：Tool Contract 与完整练习案例

## 1. 一个工具契约包含什么

V1 的工具不只是一个 Python 函数，还包含以下元数据：

| 契约部分 | 作用 |
|---|---|
| `name` | Agent 和 ToolRegistry 使用的稳定名称 |
| `description` | 告诉模型何时使用、何时不要使用 |
| `input_model` | 校验模型或调用方传入的参数 |
| `output_model` | 限制返回结构，避免任意内部对象泄漏 |
| `side_effect` | 区分 `READ_ONLY` 与 `WRITE` |
| `timeout_seconds` | 后续 Worker 实施超时的配置来源 |
| `_run()` | 已校验输入后的实际业务行为 |

`base.py` 已提供统一的 `run(raw_input)`：先校验输入，再调用你实现的 `_run(payload)`，最后校验输出。第一周重点不是继承体系，而是理解**不可信输入必须在边界被校验**。

## 2. 只读与写工具

- `READ_ONLY`：查询设备、检索手册；后续可以设计有限自动重试；
- `WRITE`：创建工单、发送通知；后续需要审批、幂等和副作用审计。

本周的 `create_mock_work_order` 只是本地模拟写入。**它能够创建一条记录，不代表已经实现可靠幂等。**第 7 周会专门处理重复请求、崩溃和 UNKNOWN 状态。

## 3. 完整案例：温度状态判断

先阅读：

- `src/agentrunlite/tools/example_temperature.py`
- `tests/week01/test_example_temperature.py`

这个例子完整展示了：

```text
输入模型
→ 字段约束
→ 纯函数业务行为
→ 输出模型
→ 正常／边界／异常测试
```

它的业务规则是教学示例：低于 60℃ 为 `normal`，60～79℃ 为 `warning`，80℃ 及以上为 `critical`。边界测试必须明确 60℃ 和 80℃ 属于哪一档，避免条件写成 `>` 还是 `>=` 全凭猜测。

你可以先运行：

```bash
python -m pytest tests/week01/test_example_temperature.py -v
```

然后新增一个 79℃ 的测试，判断它应该是 `warning` 还是 `critical`。这个练习很小，但体现了“规则必须先明确，再写代码和测试”。

## 4. 本周三个正式工具

### `get_asset_info`

输入只包含设备 ID；输出为设备基础信息。找不到设备时抛出 `ToolNotFoundError`，不要返回看似成功的空设备。

### `retrieve_manual_section`

输入为查询词和 `top_k`；输出为手册片段列表。第一周使用简单关键词匹配即可，不实现向量检索，也不调用 LLM。没有匹配结果时返回空列表，便于后续 Agent 明确处理“证据不足”。

### `create_mock_work_order`

输入为设备 ID、报警摘要和候选原因；输出为模拟工单。内存存储只用于本周练习，服务重启后数据消失是可以接受的；第 2 周才开始引入持久化。

## 5. 错误处理约定

- 输入格式或约束错误：Pydantic `ValidationError`；
- 业务对象不存在：`ToolNotFoundError`；
- 当前练习中的其他业务错误：使用含义明确的异常，不把所有错误都吞掉后返回 `ok=False`；
- 不让模型看到文件路径、环境变量、密钥或内部堆栈；这些留给本地开发日志。

后续 Runtime 会将异常映射为结构化工具事件，本周不需要提前实现。
