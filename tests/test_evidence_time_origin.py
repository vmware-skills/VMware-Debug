import pytest

from vmware_debug.ops.cases import api
from vmware_debug.ops.cases.evidence import load_evidence


@pytest.mark.parametrize('fetched,basis', [(None, 'submission_time_fallback'), ('2026-12-16T06:17:05Z', 'caller_reported')])
def test_fetch_claim_and_local_recording_time_stay_distinct(tmp_path, monkeypatch, fetched, basis):
    monkeypatch.setenv('OPS_HOME', str(tmp_path))
    monkeypatch.setattr(api, 'utc_now', lambda: '2026-12-16T12:00:00Z')
    cid = api.open_case(summary='time provenance', determined_by='original trace')['case_id']
    api.submit_evidence(cid, 'vmware-aria', 'get_resource', {}, 'one resource', fetched_at=fetched)
    item = load_evidence(cid)[0].to_json()
    assert item['fetched_at'] == (fetched or '2026-12-16T12:00:00Z')
    assert item['recorded_at'] == '2026-12-16T12:00:00Z'
    assert item['fetched_at_basis'] == basis
    assert item['time_source'] is None


def test_old_evidence_keeps_unknown_recording_origin():
    from vmware_debug.ops.cases.evidence import Evidence

    old = Evidence.from_json(dict(source_skill='vmware-aria', source_tool='get_resource',
                                 query={}, summary='old', fetched_at='2026-12-16T06:17:05Z'))
    assert old.to_json()['recorded_at'] is None
    assert old.to_json()['fetched_at_basis'] is None
    assert old.fetched_at == '2026-12-16T06:17:05Z'
