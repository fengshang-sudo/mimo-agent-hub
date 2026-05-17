"""简单对话示例 - 单 Agent 模式"""
from agent_hub import Orchestrator, Agent

def main():
    orchestrator = Orchestrator()
    orchestrator.register_agent(Agent("assistant", role="通用助手"))

    print("MiMo Agent Hub - 简单对话模式 (输入 'quit' 退出)")
    while True:
        user_input = input("\n你: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            break
        response = orchestrator.run(user_input, auto_decompose=False)
        print(f"\n助手: {response}")

if __name__ == "__main__":
    main()
