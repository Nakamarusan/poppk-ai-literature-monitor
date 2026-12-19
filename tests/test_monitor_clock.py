"""Offline checks for delayed, repeated and out-of-order cron events."""
import datetime as dt
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import monitor_clock as clock
from src.core import JST, UTC, load_json, save_json
from src.literature_monitor import FetchResult, main as monitor

DATE = "2026-12-20"


def instant(hour, minute=0, second=0):
    return dt.datetime(2026, 12, 20, hour, minute, second, tzinfo=JST).astimezone(UTC)


class ClockTests(unittest.TestCase):
    def tick(self, now, event="schedule", state=None):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "output"
            output.touch()
            env = {"GITHUB_OUTPUT": str(output), "GITHUB_EVENT_NAME": event}
            with (patch.dict(os.environ, env), patch.object(clock, "_now", return_value=now),
                  patch.object(clock, "load_json", return_value=state or {}),
                  patch.object(clock.time, "sleep") as wait):
                clock.main()
            return output.read_text(), wait

    def test_prepares_two_minutes_before_seven_and_waits_for_actual_start(self):
        output, wait = self.tick(instant(6, 43))
        self.assertEqual(output, f"search_date={DATE}\n")
        wait.assert_called_once_with(15 * 60)
        with (patch.object(clock, "_now", side_effect=[instant(6, 58, 32), instant(7)]),
              patch.object(clock.time, "sleep") as wait):
            self.assertEqual(clock.start_scan({}, DATE), instant(7))
            wait.assert_called_once_with(88)

    def test_overnight_and_push_checks_do_not_dispatch_or_wait(self):
        for now, event in [(instant(0, 53), "schedule"), (instant(5, 59), "schedule"),
                           (instant(6, 43), "push"), (instant(10), "push")]:
            output, wait = self.tick(now, event)
            self.assertEqual(output, "")
            wait.assert_not_called()

    def test_late_trigger_catches_up_immediately_and_stale_dispatch_is_rejected(self):
        now = instant(9, 58, 57)
        output, wait = self.tick(now)
        self.assertEqual(output, f"search_date={DATE}\n")
        wait.assert_not_called()
        with patch.object(clock, "_now", return_value=now):
            self.assertIsNone(clock.start_scan({}, "2026-12-19"))
            self.assertEqual(clock.start_scan({}, DATE), now)

    def test_delivery_skips_search_unless_incomplete_or_pending(self):
        state = {"last_success_utc": instant(7).isoformat(), "last_delivery_date_jst": DATE}
        self.assertEqual(self.tick(instant(10), state=state)[0], "")
        with patch.object(clock, "_now", return_value=instant(10)):
            self.assertIsNone(clock.start_scan(state, DATE))
        for update in [{"pending_notifications": [{"marker": "pending"}]}, {"last_success_utc": ""}]:
            self.assertIsNotNone(clock.next_scan({**state, **update}, instant(10)))

    def test_late_scan_has_one_spaced_retry_and_resets_on_next_jst_day(self):
        state = {}
        for now, expected in [(instant(9, 58), True), (instant(10, 6), False),
                              (instant(10, 18), True), (instant(18), False)]:
            with patch.object(clock, "_now", return_value=now):
                self.assertEqual(clock.start_scan(state, DATE) is not None, expected)
        self.assertEqual(state["scheduled_scan"]["attempt"], 2)
        tomorrow = instant(7) + dt.timedelta(days=1)
        self.assertEqual(clock.next_scan(state, tomorrow), tomorrow)

    def test_late_retry_does_not_spill_over_midnight(self):
        state = {}
        with patch.object(clock, "_now", return_value=instant(23, 50)):
            clock.start_scan(state, DATE)
        self.assertIsNone(clock.next_scan(state, instant(23, 59)))

    @patch("src.literature_monitor.fetch_sources", return_value=FetchResult(required_successes=1))
    def test_monitor_persists_the_attempt_and_skips_duplicate_dispatch(self, fetch):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            state = root / "state.json"
            catalog = root / "catalog.json"
            args = ["--state", str(state), "--catalog", str(catalog),
                    "--report-dir", str(root / "reports"), "--no-notify"]
            config = load_json(Path("config.json"))
            config["historical_fallback"]["enabled"] = False
            save_json(root / "config.json", config)
            args.extend(["--config", str(root / "config.json")])
            with patch.dict(os.environ, {"SCHEDULED_DATE": DATE}):
                for when in [instant(7), instant(7, 9), instant(7, 20), instant(8)]:
                    with patch.object(clock, "_now", return_value=when):
                        self.assertEqual(monitor(args), 0)
            self.assertEqual(fetch.call_count, 2)
            self.assertEqual(load_json(state)["scheduled_scan"]["attempt"], 2)
            self.assertEqual(load_json(catalog)["last_scan_at"], f"{DATE} 07:20 JST")


if __name__ == "__main__":
    unittest.main()
