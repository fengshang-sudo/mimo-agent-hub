"""工作流 YAML 验证器"""
from __future__ import annotations
from typing import Any


REQUIRED_FIELDS = {"agent", "action"}


def validate_workflow(definition: dict) -> list[str]:
    """验证工作流定义，返回错误列表。"""
    errors = []
    if "name" not in definition:
        errors.append("缺少 'name' 字段")
    if "steps" not in definition:
        errors.append("缺少 'steps' 字段")
        return errors

    for i, step in enumerate(definition["steps"]):
        for field in REQUIRED_FIELDS:
            if field not in step:
                errors.append(f"步骤 {i+1} 缺少 '{field}' 字段")
    return errors
