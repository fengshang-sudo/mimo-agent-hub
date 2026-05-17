# 🤖 MiMo Agent Hub

基于小米 MiMo 大模型的多智能体协作框架，支持任务分解、Agent 编排和自动化工作流执行。

## ✨ 特性

- **多 Agent 协作**：支持多个 Agent 协同完成复杂任务
- **任务智能分解**：自动将复杂任务拆解为子任务
- **工作流引擎**：可视化定义和执行自动化工作流
- **MiMo 深度集成**：基于 MiMo-V2.5-Pro 的推理能力，支持长上下文和复杂推理
- **插件系统**：可扩展的工具/插件架构
- **会话记忆**：支持多轮对话和上下文记忆

## 🏗️ 架构

```
┌─────────────────────────────────────┐
│           User Interface            │
├─────────────────────────────────────┤
│         Orchestrator (调度器)        │
│  ┌─────┐  ┌─────┐  ┌─────┐         │
│  │Agent│  │Agent│  │Agent│  ...     │
│  │  A  │  │  B  │  │  C  │         │
│  └──┬──┘  └──┬──┘  └──┬──┘         │
│     └────────┼────────┘             │
│         Task Decomposer            │
├─────────────────────────────────────┤
│       MiMo-V2.5-Pro API            │
├─────────────────────────────────────┤
│      Plugin / Tool System          │
└─────────────────────────────────────┘
```

## 🚀 快速开始

### 环境要求

- Python 3.10+
- MiMo API Key（[申请地址](https://100t.xiaomimimo.com)）

### 安装

```bash
git clone https://github.com/fengshang-sudo/mimo-agent-hub.git
cd mimo-agent-hub
pip install -r requirements.txt
cp .env.example .env  # 填入你的 MiMo API Key
```

### 使用

```python
from agent_hub import Orchestrator, Agent

# 初始化调度器
orchestrator = Orchestrator(api_key="your-mimo-api-key")

# 注册 Agent
orchestrator.register_agent(Agent("researcher", role="信息搜集"))
orchestrator.register_agent(Agent("coder", role="代码编写"))
orchestrator.register_agent(Agent("reviewer", role="代码审查"))

# 执行任务
result = orchestrator.run("帮我写一个 REST API，实现用户管理的 CRUD 操作")
print(result)
```

### 工作流定义

```yaml
# workflows/code_review.yaml
name: 代码审查工作流
steps:
  - agent: coder
    action: generate_code
    input: "{task}"
  - agent: reviewer
    action: review_code
    input: "{prev_output}"
  - agent: coder
    action: fix_code
    input: "{prev_output}"
    condition: "has_issues"
```

```python
orchestrator.run_workflow("code_review", task="实现一个文件上传接口")
```

## 📁 项目结构

```
mimo-agent-hub/
├── agent_hub/
│   ├── __init__.py
│   ├── core/
│   │   ├── orchestrator.py    # 调度器核心
│   │   ├── agent.py           # Agent 基类
│   │   ├── task.py            # 任务分解器
│   │   └── memory.py          # 会话记忆
│   ├── plugins/
│   │   ├── base.py            # 插件基类
│   │   ├── web_search.py      # 网页搜索
│   │   ├── code_exec.py       # 代码执行
│   │   └── file_ops.py        # 文件操作
│   └── workflows/
│       ├── engine.py          # 工作流引擎
│       └── parser.py          # YAML 解析
├── examples/
│   ├── simple_chat.py
│   ├── code_generation.py
│   └── research_agent.py
├── tests/
│   ├── test_orchestrator.py
│   ├── test_agent.py
│   └── test_workflow.py
├── workflows/
│   ├── code_review.yaml
│   └── research_report.yaml
├── requirements.txt
├── .env.example
└── README.md
```

## 🔧 配置

```env
MIMO_API_KEY=your-api-key
MIMO_MODEL=mimo-v2.5-pro
MIMO_BASE_URL=https://api.xiaomimimo.com/v1
MAX_AGENTS=10
MEMORY_WINDOW=50
```

## 📊 性能

| 指标 | MiMo-V2.5-Pro | Claude Opus | GPT-4o |
|------|:---:|:---:|:---:|
| Token 效率 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| 长上下文 | 100万 Token | 20万 Token | 12.8万 Token |
| Agent 编排 | 原生支持 | 需适配 | 需适配 |
| 代码任务 | 全球前五 | 优秀 | 优秀 |

## 🤝 Contributing

欢迎提交 Issue 和 PR！

## 📄 License

MIT License
