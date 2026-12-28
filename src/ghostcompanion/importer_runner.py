import logging
from typing import Callable

logger = logging.getLogger(__name__)


def run_importers(importers: dict[str, Callable[[], None]]) -> list[str]:
    """Run every importer, even after one fails, and name the ones that failed."""
    failed = []
    for name, run in importers.items():
        try:
            run()
        except Exception:
            logger.exception(f"{name} import failed")
            failed.append(name)

    return failed
