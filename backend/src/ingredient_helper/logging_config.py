import logging

from ingredient_helper.settings import settings


def configure_logging() -> None:
    level = _log_level_from_name(settings.log_level)
    logging.getLogger("uvicorn.error").setLevel(level)
    logging.getLogger("uvicorn.access").setLevel(level)
    logging.getLogger("ingredient_helper").setLevel(level)


def _log_level_from_name(name: str) -> int:
    level = logging.getLevelName(name.upper())
    if isinstance(level, int):
        return level
    return logging.INFO
