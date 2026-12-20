"""The published Log Insight timestamp_ms carrier preserves its declared unit."""

from datetime import datetime, timezone

import pytest

from vmware_debug.envelope import normalize_events


def test_log_insight_result_row_normalizes_without_submission_time_fallback():
    at = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
    row = {
        "timestamp_ms": int(at.timestamp() * 1000),
        "text": "source log",
        "fields": {"hostname": "lab"},
    }
    event = normalize_events([row], source="vmware-log-insight")[0]
    assert event.ts == at.timestamp()
    assert event.source == "vmware-log-insight"


def test_explicit_milliseconds_are_not_guessed_as_seconds():
    assert normalize_events([{"timestamp_ms": 1500, "text": "epoch fixture"}])[0].ts == 1.5


@pytest.mark.parametrize("value", [True, None, "private-invalid", float("nan"), float("inf")])
def test_invalid_millisecond_timestamp_is_rejected(value):
    with pytest.raises(ValueError):
        normalize_events([{"timestamp_ms": value, "text": "log"}])
