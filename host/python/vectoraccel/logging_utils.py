"""Structured local logging for reproducible device operations."""

from __future__ import annotations

from datetime import datetime, timezone
import json
import logging
from pathlib import Path
from typing import Any


class JsonLineFormatter(logging.Formatter):
    """Format one operation as a stable JSON object per line."""

    def format(self, record: logging.LogRecord) -> str:
        event = dict(getattr(record, "event", {}))
        event.setdefault("timestamp_utc", datetime.now(timezone.utc).isoformat())
        return json.dumps(event, sort_keys=True, ensure_ascii=False)


def default_log_path() -> Path:
    return Path(__file__).resolve().parents[3] / "logs" / "vectoraccel.jsonl"


def configure_logging(path: str | Path | None = None) -> logging.Logger:
    """Create a dedicated logger; this does not alter global logging config."""

    log_path = Path(path) if path is not None else default_log_path()
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(f"vectoraccel.{log_path.resolve()}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    if not logger.handlers:
        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(JsonLineFormatter())
        logger.addHandler(handler)
    return logger


def log_event(
    logger: logging.Logger | None,
    *,
    operation: str,
    status: str,
    sdk_version: str | None = None,
    model: str | None = None,
    serial: str | None = None,
    exception: BaseException | None = None,
    **details: Any,
) -> None:
    if logger is None:
        return
    event: dict[str, Any] = {
        "operation": operation,
        "status": status,
        "sdk_version": sdk_version,
        "device_model": model,
        "serial": serial,
    }
    event.update(details)
    if exception is not None:
        event["exception"] = {
            "type": type(exception).__name__,
            "message": str(exception),
        }
    logger.info("vectoraccel operation", extra={"event": event})

