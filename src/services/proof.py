def proof_received(signature: str | None, photo: str | None) -> bool:
    return bool(signature or photo)
