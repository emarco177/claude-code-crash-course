"""Void an unused shipping label."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/parcels/void"
MAX_ATTEMPTS = 5

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
