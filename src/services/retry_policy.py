"""Resolve per-route retry counts for upstream dispatch calls."""

DEFAULT_ATTEMPTS = 4


def attempts_for(override: int | None) -> int:
    return DEFAULT_ATTEMPTS if override is None else override
