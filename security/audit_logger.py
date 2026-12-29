"""Structured audit logger for signals, risk decisions, and system events. No secrets."""
import structlog
from datetime import datetime

log = structlog.get_logger()

def log_event(event_type: str, details: dict):
    """Log an audit event with timestamp. Prefer immutable stores in production."""
    event = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "event": event_type,
        **details
    }
    log.info("audit", **event)
    # In production: append to encrypted, append-only log or SIEM
