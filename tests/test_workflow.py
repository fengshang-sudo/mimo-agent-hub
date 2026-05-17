"""工作流验证测试"""
import pytest
from agent_hub.workflows.parser import validate_workflow


class TestWorkflowParser:
    def test_valid_workflow(self):
        wf = {
            "name": "test",
            "steps": [{"agent": "a", "action": "run"}],
        }
        assert validate_workflow(wf) == []

    def test_missing_name(self):
        wf = {"steps": [{"agent": "a", "action": "run"}]}
        errors = validate_workflow(wf)
        assert any("name" in e for e in errors)

    def test_missing_steps(self):
        wf = {"name": "test"}
        errors = validate_workflow(wf)
        assert any("steps" in e for e in errors)

    def test_step_missing_agent(self):
        wf = {"name": "test", "steps": [{"action": "run"}]}
        errors = validate_workflow(wf)
        assert any("agent" in e for e in errors)
