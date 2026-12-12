"""Validate and accept an order."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/orders/accept"
MAX_ATTEMPTS = 3

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
