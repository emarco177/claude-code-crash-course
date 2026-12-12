"""Check that the documented attempts match all dispatch route modules."""

import importlib
import pkgutil
import re
from pathlib import Path

from src import routes


def main() -> None:
    path = Path(__file__).resolve().parent / "docs" / "api.md"
    entries = re.findall(r"^\| (\w+) \| (/\S+) \| (\d+) \|$", path.read_text(), re.MULTILINE)
    documented = {(method, path): int(attempts) for method, path, attempts in entries}
    actual = {}
    for route in pkgutil.iter_modules(routes.__path__, prefix="src.routes."):
        policy = importlib.import_module(route.name).route_policy()
        actual[(policy["method"], policy["path"])] = policy["max_attempts"]

    if len(documented) != len(entries) or documented != actual:
        raise SystemExit(f"Route policies do not match the documentation.\nDocs: {documented}\nCode: {actual}")
    print(f"Verified all {len(actual)} route policies against docs/api.md.")


if __name__ == "__main__":
    main()
