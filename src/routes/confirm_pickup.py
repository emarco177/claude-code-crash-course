"""Confirm a carrier pickup."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/pickups/confirm"
MAX_ATTEMPTS = 2

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
