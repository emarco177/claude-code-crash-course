def is_terminal(status: str) -> bool:
    return status in {"delivered", "cancelled", "returned"}
