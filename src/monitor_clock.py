"""Plan automated scans by actual Japan time, independent of cron delivery order."""
from __future__ import annotations

import datetime as dt
import os
import time
from pathlib import Path
from typing import Any

from .core import JST, UTC, load_json
from .delivery import should_skip_retry

SETUP_TIME = dt.timedelta(minutes=2)
RETRY_INTERVAL = dt.timedelta(minutes=20)


def _now() -> dt.datetime:
    return dt.datetime.now(UTC)


def next_scan(state: dict[str, Any], now: dt.datetime) -> dt.datetime | None:
    """Allow one initial scan and at most one retry per JST day."""
    local = now.astimezone(JST)
    if local.hour < 6 or should_skip_retry(state, local.date()):
        return None
    target = local.replace(hour=7, minute=0, second=0, microsecond=0)
    previous = state.get("scheduled_scan", {})
    if previous.get("date") == local.date().isoformat():
        if previous["attempt"] >= 2:
            return None
        target = dt.datetime.fromisoformat(previous["started_at"]) + RETRY_INTERVAL
        if target.date() != local.date():
            return None
    return target


def start_scan(state: dict[str, Any], requested_date: str) -> dt.datetime | None:
    """Recheck the latest main state under the monitor's concurrency lock."""
    now = _now()
    target = next_scan(state, now)
    if target is None or target.date().isoformat() != requested_date:
        return None
    if target - now > SETUP_TIME:
        # A second queued dispatch must not start a premature retry.
        return None
    if now < target:
        time.sleep((target - now).total_seconds())
        now = _now()
    local = now.astimezone(JST)
    if now < target or local.date() != target.date():
        return None
    previous = state.get("scheduled_scan", {})
    attempt = 2 if previous.get("date") == requested_date else 1
    state["scheduled_scan"] = {
        "date": requested_date, "attempt": attempt, "started_at": local.isoformat()
    }
    return now


def main() -> None:
    state = load_json(Path("state/seen.json"), {})
    now = _now().astimezone(JST)
    target = next_scan(state, now)
    print(f"Clock: {now.isoformat()}. Earliest eligible scan: {target}.", flush=True)
    if target is None or os.getenv("GITHUB_EVENT_NAME") != "schedule":
        return
    # Wait outside the monitor's concurrency group, leaving manual runs and
    # validation jobs free. Give checkout and tests a head start.
    delay = (target - SETUP_TIME - now).total_seconds()
    if delay > 0:
        time.sleep(delay)
    if _now().astimezone(JST).date() == target.date():
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            print(f"search_date={target.date()}", file=output)


if __name__ == "__main__":
    main()
