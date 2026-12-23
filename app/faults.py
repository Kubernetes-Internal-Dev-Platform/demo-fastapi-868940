"""Faults for testing releases, switched on by the FAULT setting. Off by default."""

import asyncio
import itertools
import os

FAULT = os.environ.get("FAULT", "")
_count = itertools.count()

if FAULT == "crash":
    raise SystemExit("FAULT=crash: stopping at start")


async def strike(path: str) -> int | None:
    """Delay a request, or return the status it must fail with."""
    if path == "/readyz":
        return 503 if FAULT == "unready" else None
    if not path.startswith("/hello"):
        return None
    if FAULT == "slow":
        await asyncio.sleep(2)
    if FAULT == "errors" and next(_count) % 5 == 0:
        return 500
    return 404 if FAULT == "business" else None
