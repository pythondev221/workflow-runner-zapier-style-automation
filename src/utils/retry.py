import time
from typing import Callable, Any


def run_with_retries(fn: Callable[[], Any], retries: int = 2, delay_sec: float = 1.0, logger=None):
    last_err = None
    for attempt in range(retries + 1):
        try:
            return fn()
        except Exception as e:
            last_err = e
            if logger:
                logger.warning(f"Attempt {attempt + 1}/{retries + 1} failed: {e}")
            if attempt < retries:
                time.sleep(delay_sec)
    raise last_err
