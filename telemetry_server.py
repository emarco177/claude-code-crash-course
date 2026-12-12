"""Seeded carrier telemetry. The audit tools read fixtures only."""

from datetime import datetime, timedelta, timezone
from random import Random

from fastmcp import FastMCP

mcp = FastMCP("Dispatch Telemetry")
REGIONS = ("amsterdam", "dublin", "frankfurt", "madrid", "paris", "stockholm")
ROUTES = (
    "/orders/accept", "/drivers/assign", "/orders/cancel", "/parcels/label",
    "/quotes/delivery", "/pickups/confirm", "/orders/dispatch", "/depots",
    "/tracking", "/deliveries/record", "/deliveries/reschedule", "/parcels/void",
)
INCIDENTS = {
    "dublin": "/orders/dispatch",
    "madrid": "/tracking",
    "stockholm": "/parcels/void",
}
START = datetime(2026, 11, 16, 9, tzinfo=timezone.utc)


@mcp.tool
def regions() -> list[str]:
    """List the regional snapshots available for the current dispatch audit."""
    return list(REGIONS)


@mcp.tool
def audit_snapshot(region: str) -> list[dict[str, str | int]]:
    """Return all telemetry rows for one region, including staging and history."""
    if region not in REGIONS:
        raise ValueError(f"Unknown region {region!r}; choose from {', '.join(REGIONS)}")

    rng = Random(region)
    rows = []
    for index, route in enumerate(ROUTES):
        for environment, minutes in (("production", 0), ("production", 25), ("staging", 40)):
            incident = (
                (minutes == 25 and INCIDENTS.get(region) == route)
                or (minutes == 0 and index % 3 == 1)
                or (environment == "staging" and index % 4 == 2)
            )
            upstream_failures = rng.randint(24, 59) if incident else rng.randint(0, 12)
            rows.append({
                "route": route,
                "environment": environment,
                "observed_at": (START + timedelta(minutes=minutes + index)).isoformat(),
                "signal": "retry_amplification" if incident else "within_budget",
                "upstream_failures": upstream_failures,
                "requests": rng.randint(600, 4900),
                "latency_p95_ms": rng.randint(380, 900) if incident else rng.randint(45, 260),
                "carrier": rng.choice(["Northline", "ParcelPost", "Swift Freight"]),
                "sample_id": f"{region}-{index:02d}-{minutes:02d}",
                "observation": (
                    "Repeated carrier requests followed the initial upstream failure."
                    if incident else "Observed request volume stayed within the carrier retry budget."
                ),
            })
    rng.shuffle(rows)
    return rows


if __name__ == "__main__":
    mcp.run(transport="stdio", show_banner=False)
