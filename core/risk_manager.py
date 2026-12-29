"""Independent risk manager with multiple advanced gates. Strategy-agnostic."""
import structlog

log = structlog.get_logger()

class RiskManager:
    def __init__(self, max_position_pct=0.04, max_daily_loss_pct=0.015, max_orders_per_hour=8):
        self.max_position_pct = max_position_pct
        self.max_daily_loss_pct = max_daily_loss_pct
        self.max_orders_per_hour = max_orders_per_hour
        self.kill_switch = False
        self.daily_loss = 0.0
        self.order_count = 0
        self.anomaly_threshold = 3.0  # size multiplier vs expected

    def check_order(self, symbol: str, size: float, capital: float, current_exposure: float, volatility: float = 1.0) -> bool:
        if self.kill_switch:
            log.warning("Kill switch active - order blocked")
            return False
        # Dynamic max based on vol (higher vol = smaller size)
        dynamic_max = capital * self.max_position_pct * min(1.0, 2.0 / max(volatility, 0.5))
        if size > dynamic_max:
            log.warning("Position size exceeds dynamic limit", size=size, limit=dynamic_max, vol=volatility)
            return False
        if current_exposure + size > capital * 0.25:  # Total exposure cap
            log.warning("Total exposure would exceed 25%")
            return False
        if abs(self.daily_loss) > capital * self.max_daily_loss_pct:
            log.warning("Daily loss limit hit")
            return False
        if self.order_count > self.max_orders_per_hour:
            log.warning("Order rate limit hit")
            return False
        # Anomaly check (placeholder)
        expected_size = capital * 0.02
        if size > expected_size * self.anomaly_threshold:
            log.warning("Anomaly: size much larger than expected")
            return False
        self.order_count += 1
        return True

    def status(self) -> dict:
        return {
            "kill_switch": self.kill_switch,
            "daily_loss": self.daily_loss,
            "orders": self.order_count,
            "max_position_pct": self.max_position_pct,
            "anomaly_threshold": self.anomaly_threshold,
        }

    def activate_kill_switch(self):
        self.kill_switch = True
        log.critical("KILL SWITCH ACTIVATED")
