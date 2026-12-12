"""Save proof of delivery."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/deliveries/record"
MAX_ATTEMPTS = None

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
