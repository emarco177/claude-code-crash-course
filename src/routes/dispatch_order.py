"""Send the order to a carrier."""

from src.services.retry_policy import attempts_for

METHOD = "POST"
PATH = "/orders/dispatch"
MAX_ATTEMPTS = 4

def route_policy() -> dict[str, str | int]:
    return {"method": METHOD, "path": PATH, "max_attempts": attempts_for(MAX_ATTEMPTS)}
