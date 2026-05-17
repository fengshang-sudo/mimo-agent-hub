"""Agent 测试"""
import pytest
from agent_hub.core.agent import Agent, AgentStatus


class TestAgent:
    def test_create_agent(self):
        agent = Agent("test", role="测试角色")
        assert agent.name == "test"
        assert agent.status == AgentStatus.IDLE

    def test_execute_default(self):
        agent = Agent("test", role="测试")
        result = agent.execute("greet", "hello")
        assert "test" in result
        assert agent.status == AgentStatus.IDLE

    def test_custom_handler(self):
        agent = Agent("test", role="测试")
        agent.register_handler("double", lambda data, ctx: data * 2)
        result = agent.execute("double", "ha")
        assert result == "haha"

    def test_history(self):
        agent = Agent("test", role="测试")
        agent.add_message("user", "hello")
        agent.add_message("assistant", "hi")
        assert len(agent.history) == 2
        agent.clear_history()
        assert len(agent.history) == 0
