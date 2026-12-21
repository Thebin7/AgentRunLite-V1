# 第一周：Python、Pydantic、Tool Contract 与 pytest

## 本周目标

完成一周后，你应该能够独立说明并实现：

1. 为什么 Agent 工具需要明确的输入／输出 Schema，而不是直接传递任意字典；
2. 如何使用 Pydantic 定义字段、默认值、范围约束和嵌套模型；
3. 如何区分只读工具与写工具；
4. 如何为一个工具编写正常、边界和异常测试；
5. 三个 V1 工具的基本契约：`get_asset_info`、`retrieve_manual_section`、`create_mock_work_order`。

本周**不追求**完成 Agent Loop、数据库、Worker 或恢复机制。那些模块在后续周次逐步实现。

## 建议学习顺序（6～8 小时）

| 学习块 | 内容 | 预计时间 | 产出 |
|---|---|---:|---|
| 1 | 阅读 `01-python-types-and-pydantic.md`，运行其中小例子 | 1～1.5 小时 | Pydantic 小练习 |
| 2 | 阅读 `02-tool-contracts.md` 和完整温度示例 | 1 小时 | 画出三个工具的输入／输出 |
| 3 | 阅读 `03-pytest.md`，研究完整示例测试 | 1 小时 | 正常／边界／异常测试清单 |
| 4 | 完成 `exercises.md` 和 `src/agentrunlite/tools/` 中的 TODO | 2～3 小时 | 三个工具及学生测试 |
| 5 | 不看资料复述契约，运行检查并复盘 | 0.5～1 小时 | `week01-review.md` |

时间不足时按学习块顺延，不要跳过测试。

## 文件导航

```text
docs/week01/
├── README.md                         # 当前文件
├── 01-python-types-and-pydantic.md   # Schema 基础
├── 02-tool-contracts.md              # 工具契约与完整案例
├── 03-pytest.md                      # 测试方法
└── exercises.md                      # 本周练习

src/agentrunlite/tools/
├── base.py                           # 已提供：工具基类和副作用类型
├── example_temperature.py            # 已提供：完整教学案例
├── asset.py                          # 你完成：设备查询
├── manual.py                         # 你完成：手册检索
└── work_order.py                     # 你完成：模拟工单

tests/week01/
├── test_example_temperature.py       # 已提供：完整测试案例
├── test_tool_contract.py             # 已提供：基础契约检查
├── test_asset_tool.py                # 你完成
├── test_manual_tool.py               # 你完成
└── test_work_order_tool.py           # 你完成
```

## AI 使用规则

- 可以先问 AI 解释概念、审查错误和提示测试遗漏。
- 不要直接要求“补完整个第一周”或“实现所有 TODO”。
- 每个工具先自己写字段、约束和测试，再让我审查。
- AI 给出的代码必须逐行理解；不能解释的代码不要合并。
- 完成后关闭代码，手写一个简化版工具，验证自己是否真正掌握。

## 本周验收

运行：

```bash
python -m pytest tests/week01
python scripts/check_week01.py
```

初始仓库中的学生测试会显示 `skipped`，这是刻意保留的练习位置。完成时应满足：

- [ ] 所有学生 TODO 已完成；
- [ ] 学生测试的 `skip` 标记已移除；
- [ ] 每个工具至少有正常、输入异常、业务异常三类测试；
- [ ] 写工具有明确的 `WRITE` 标记；
- [ ] 不读取或连接真实设备；
- [ ] 能解释为什么输入模型默认禁止额外字段；
- [ ] 能解释为什么 V1 的模拟工单暂时不代表实现了可靠幂等；
- [ ] 能不看代码写出 `GetAssetInfoInput` 和一条正常测试。

最后复制 `docs/week01/week01-review.md` 中的问题，用自己的话完成复盘。
