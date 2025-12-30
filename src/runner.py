from typing import Dict, Any

from src.steps.http_step import run_http_step
from src.steps.transform_step import run_transform_step
from src.steps.output_step import run_output_step


def run_workflow(workflow: Dict[str, Any], profile: Dict[str, Any], input_data: Dict[str, Any], logger):
    steps = workflow.get("steps", [])
    if not steps:
        raise ValueError("Workflow has no steps.")

    if len(steps) > 3:
        raise ValueError("Scope limit: MVP supports max 3 steps per workflow.")

    context = {
        "input": input_data,
        "data": {},       # transform output goes here
        "http": {},       # http step output goes here
        "profile": profile,
        "meta": {"workflow_name": workflow.get("name", "workflow")},
    }

    for idx, step in enumerate(steps, start=1):
        step_type = (step.get("type") or "").strip().lower()
        step_cfg = step.get("config", {}) or {}

        logger.info(f"Step {idx}/{len(steps)}: {step_type}")

        if step_type == "transform":
            context = run_transform_step(context, step_cfg, logger)
        elif step_type == "http":
            context = run_http_step(context, step_cfg, logger)
        elif step_type == "output":
            context = run_output_step(context, step_cfg, logger)
        else:
            raise ValueError(f"Unsupported step type in MVP: {step_type}")

    return context
