def slot_minutes(start_minutes: int, end_minutes: int) -> int:
    return (end_minutes - start_minutes) % 1440
