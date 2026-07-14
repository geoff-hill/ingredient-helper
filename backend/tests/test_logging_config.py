import logging

from ingredient_helper.logging_config import configure_logging
from ingredient_helper.settings import settings


def test_configure_logging_uses_configured_threshold(monkeypatch) -> None:
    monkeypatch.setattr(settings, "log_level", "ERROR")

    configure_logging()

    assert logging.getLogger("uvicorn.error").level == logging.ERROR
    assert logging.getLogger("uvicorn.access").level == logging.ERROR
    assert logging.getLogger("ingredient_helper").level == logging.ERROR


def test_configure_logging_falls_back_to_info(monkeypatch) -> None:
    monkeypatch.setattr(settings, "log_level", "not-a-level")

    configure_logging()

    assert logging.getLogger("uvicorn.error").level == logging.INFO
