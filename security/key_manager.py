"""Key manager that only loads from environment. Never from files or code."""
import os
import structlog

log = structlog.get_logger()

class KeyManager:
    def __init__(self):
        self.api_key = os.getenv("EXCHANGE_API_KEY")
        self.api_secret = os.getenv("EXCHANGE_API_SECRET")
        # Never store or log actual values

    def validate_least_privilege(self) -> bool:
        """Placeholder for permission check. In production call exchange API to verify no withdrawal."""
        if not self.api_key:
            log.info("No API key present - pure paper mode")
            return True
        # Real implementation would query exchange for key permissions
        log.warning("API key present - ensure least privilege (no withdrawal), IP whitelist, and regular rotation")
        return True

    def has_keys(self) -> bool:
        return bool(self.api_key and self.api_secret)
