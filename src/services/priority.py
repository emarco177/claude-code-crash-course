def is_express(service_level: str) -> bool:
    return service_level in {"same_day", "next_day"}
