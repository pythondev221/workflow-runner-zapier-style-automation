import json
from typing import Dict, Any

import requests

from src.utils.retry import run_with_retries
from src.utils.templating import render_dict


def run_http_step(context: Dict[str, Any], cfg: Dict[str, Any], logger):
    method = cfg.get("method", "GET").upper()
    url = cfg.get("url")
    if not url:
        raise ValueError("HTTP step requires 'url'.")

    timeout = int(context.get("profile", {}).get("settings", {}).get("default_timeout_sec", 20))
    retries = int(cfg.get("retries", 2))
    delay_sec = float(cfg.get("delay_sec", 1.0))

    headers = cfg.get("headers", {})
    body = cfg.get("body", None)
    params = cfg.get("params", None)

    # Apply templating safely
    url_t = render_dict(url, context)
    headers_t = render_dict(headers, context)
    params_t = render_dict(params, context) if params is not None else None
    body_t = render_dict(body, context) if body is not None else None

    def do_request():
        logger.info(f"HTTP {method} {url_t}")
        resp = requests.request(
            method=method,
            url=url_t,
            headers=headers_t,
            params=params_t,
            json=body_t if isinstance(body_t, (dict, list)) else None,
            data=None if isinstance(body_t, (dict, list)) else body_t,
            timeout=timeout,
        )
        # Raise for 4xx/5xx
        resp.raise_for_status()
        return resp

    resp = run_with_retries(do_request, retries=retries, delay_sec=delay_sec, logger=logger)

    # Try JSON; fallback to text
    try:
        data = resp.json()
    except Exception:
        data = {"text": resp.text}

    context["http"] = {
        "status_code": resp.status_code,
        "response": data,
    }
    logger.info(f"HTTP success. status_code={resp.status_code}")
    return context
