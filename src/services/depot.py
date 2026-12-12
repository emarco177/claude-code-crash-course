def depot_key(region: str, depot_id: int) -> str:
    return f"{region}-{depot_id:03d}"
