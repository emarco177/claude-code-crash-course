"""Fetch the most recent tracking event."""

from src.services.retry_policy import attempts_for

METHOD = "GET"
PATH = "/tracking"
MAX_ATTEMPTS = 4

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
