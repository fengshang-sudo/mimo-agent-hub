"""研究助手示例"""
from agent_hub import Orchestrator, Agent
from agent_hub.plugins.web_search import WebSearchPlugin

def main():
    orchestrator = Orchestrator()

    researcher = Agent("researcher", role="信息搜集与分析", tools=["web_search"])
    researcher.register_handler("search", lambda data, ctx: WebSearchPlugin().execute("search", {"query": data}))

    writer = Agent("writer", role="报告撰写", temperature=0.7)

    orchestrator.register_agent(researcher)
    orchestrator.register_agent(writer)

    task = "调研 2026 年主流开源大模型的性能对比，写一份简要报告"
    result = orchestrator.run(task)
    print(result)

if __name__ == "__main__":
    main()
