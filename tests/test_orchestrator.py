"""调度器测试"""
import pytest
from agent_hub import Orchestrator, Agent


class TestOrchestrator:
    def setup_method(self):
        self.orch = Orchestrator(api_key="test-key")

    def test_register_agent(self):
        agent = Agent("test", role="测试")
        self.orch.register_agent(agent)
        assert self.orch.get_agent("test") is not None

    def test_list_agents(self):
        self.orch.register_agent(Agent("a", role="A"))
        self.orch.register_agent(Agent("b", role="B"))
        agents = self.orch.list_agents()
        assert len(agents) == 2

    def test_run_no_agents(self):
        result = self.orch.run("test task", auto_decompose=False)
        assert "错误" in result or "未注册" in result

    def test_run_single_agent(self):
        self.orch.register_agent(Agent("bot", role="助手"))
        result = self.orch.run("你好", auto_decompose=False)
        assert "bot" in result
