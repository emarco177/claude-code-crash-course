"""List depots with capacity."""

from src.services.retry_policy import attempts_for

METHOD = "GET"
PATH = "/depots"
MAX_ATTEMPTS = None

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
