from typing import Any, Dict


def get_by_path(obj: Any, path: str) -> Any:
    cur = obj
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return ""
    return cur


def render_template(value: Any, context: Dict[str, Any]) -> Any:
    if not isinstance(value, str):
        return value

    v = value.strip()
    if v.startswith("{{") and v.endswith("}}"):
        inner = v[2:-2].strip()  # e.g. input.email
        root = inner.split(".", 1)[0]
        if root not in context:
            return ""
        if "." in inner:
            rest = inner.split(".", 1)[1]
            return str(get_by_path(context[root], rest))
        return str(context[root])

    return value


def render_dict(obj: Any, context: Dict[str, Any]) -> Any:
    # Recursively template dict/list/string
    if isinstance(obj, dict):
        return {k: render_dict(v, context) for k, v in obj.items()}
    if isinstance(obj, list):
        return [render_dict(v, context) for v in obj]
    return render_template(obj, context)
