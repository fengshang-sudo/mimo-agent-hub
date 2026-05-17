"""代码生成示例 - 多 Agent 协作"""
from agent_hub import Orchestrator, Agent

def main():
    orchestrator = Orchestrator()

    # 注册专业 Agent
    orchestrator.register_agent(Agent("architect", role="架构设计", temperature=0.5))
    orchestrator.register_agent(Agent("coder", role="代码编写", temperature=0.3))
    orchestrator.register_agent(Agent("reviewer", role="代码审查", temperature=0.4))

    task = "用 Python FastAPI 实现一个待办事项 API，包含增删改查功能"
    print(f"任务: {task}\n")
    result = orchestrator.run(task)
    print(result)

if __name__ == "__main__":
    main()
