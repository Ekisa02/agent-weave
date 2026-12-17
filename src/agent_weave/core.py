"""Core domain service for agent-weave."""

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class HealthReport:
    service: str
    status: str
    checked_at: str


def health_check() -> HealthReport:
    return HealthReport(
        service="agent-weave",
        status="ok",
        checked_at=datetime.now(timezone.utc).isoformat(),
    )
