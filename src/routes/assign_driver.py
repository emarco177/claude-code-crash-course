"""Reserve a driver for a dispatch."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/drivers/assign"
MAX_ATTEMPTS = 2

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
