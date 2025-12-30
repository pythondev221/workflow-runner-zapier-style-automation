import logging
from pathlib import Path
from datetime import datetime


def build_run_logger(workflow_name: str):
    Path("logs").mkdir(exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = "".join(c if c.isalnum() else "_" for c in workflow_name)[:50]
    log_path = Path("logs") / f"run_{safe_name}_{ts}.log"

    logger = logging.getLogger(f"workflow_runner_{ts}")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    fh = logging.FileHandler(log_path, encoding="utf-8")
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(sh)

    return logger, str(log_path)
