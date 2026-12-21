# AgentRunLite V1

一个边学边做的轻量 Agent Infra 项目：通过 MaintCopilot-Lite 工业运维示例，逐步打通 **Agent 应用 → 持久化 Runtime → 故障恢复 → 自动评测**。

## 当前状态

当前仅包含第一周内容：Python／Pydantic、Tool Contract、pytest、三个模拟工具模板。Agent Loop、数据库、Worker、恢复、重放等后续模块尚未实现，目录中的空模块用于后续周次。

## 第一周开始方式

先阅读 [`docs/week01/README.md`](docs/week01/README.md)，不要直接让 AI 补完所有 TODO。

```bash
python -m venv .venv
```

激活环境：

```powershell
# PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# Git Bash
source .venv/Scripts/activate
```

安装并运行检查：

```bash
python -m pip install -e ".[dev]"
python -m pytest tests/week01
python scripts/check_week01.py
```

仓库中带有 `TODO-STUDENT` 的代码和测试由你独立完成；`TODO-AI` 或普通样板可以后续让 AI 协助。建议先写输入、输出和测试，再实现工具。

## V1 边界

- 单 Agent，不做多智能体聊天室。
- 本地白名单工具，不执行模型生成的任意代码。
- 所有设备和工单均为模拟数据，不连接真实设备。
- PostgreSQL 兼作状态存储和任务队列，V1 不引入 Redis。
- 不做 K8s、MCP、三层 Memory、复杂前端和生产级沙箱。

## 目录

```text
AgentRunLite V1/
├── data/                  # 模拟设备、公开或自编手册、故障案例
├── docs/                  # 学习材料、周计划、设计决策
├── evals/                 # 后续评测案例与报告
├── scripts/               # 本地检查脚本
├── src/agentrunlite/
│   ├── common/            # 通用错误与类型
│   ├── tools/             # 第一周：工具协议与模拟工具
│   ├── control_plane/     # 第二周起：API 与 Run 管理
│   ├── gateway/           # 第三周起：真实模型与 FakeModel
│   ├── runtime/           # 第五周起：状态机、Worker、恢复
│   └── replay/            # 第八周起：记录与重放
├── tests/
│   ├── fixtures/          # 测试数据
│   └── week01/            # 第一周练习与验收测试
└── pyproject.toml
```
