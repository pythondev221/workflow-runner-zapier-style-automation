from typing import Dict, Any
from src.utils.templating import render_dict


def run_transform_step(context: Dict[str, Any], cfg: Dict[str, Any], logger):
    mapping = cfg.get("mapping", {})
    constants = cfg.get("add_constants", {})

    mapping_t = render_dict(mapping, context)

    out = {}
    out.update(mapping_t)
    out.update(constants)

    context["data"] = out
    logger.info(f"Transform produced fields: {list(out.keys())}")
    return context
