import pytest

from vmware_debug.ops.cases.api import get_case
from vmware_debug.ops.cases.evidence import Evidence, load_evidence, record_evidence
from vmware_debug.ops.cases.model import Scope
from vmware_debug.ops.cases.plan import plan_next
from vmware_debug.ops.cases.readiness import readiness
from vmware_debug.ops.cases.store import case_dir, create_case


@pytest.fixture
def case(tmp_path, monkeypatch):
    monkeypatch.setenv("OPS_HOME", str(tmp_path))
    return create_case(
        Scope(summary="VM slow", determined_by="trace"), at="2026-12-16T13:00:00Z"
    ).case_id


@pytest.mark.parametrize("basis", ["submission_time_fallback", "caller_reported", None])
@pytest.mark.parametrize("view", ["operator", "investigation"])
def test_report_time_roles_preserve_raw_records_and_grade(case, basis, view):
    fetched = (
        "2026-12-16T13:15:31Z" if basis == "submission_time_fallback" else "2026-12-16T13:14:13Z"
    )
    recorded = None if basis is None else "2026-12-16T13:15:31Z"
    record_evidence(
        case,
        Evidence(
            source_skill="vmware-monitor",
            source_tool="get_vm_info",
            query={},
            fetched_at=fetched,
            recorded_at=recorded,
            fetched_at_basis=basis,
            summary="identity",
        ),
    )
    before = {str(p): p.read_bytes() for p in case_dir(case).rglob("*") if p.is_file()}
    brief = get_case(case, "brief")["report"]
    report = get_case(case, view)["report"]
    row = report["observations"][0]
    assert row["fetched_at"] == (None if basis == "submission_time_fallback" else fetched)
    assert row["recorded_at"] == recorded and row["fetched_at_basis"] == basis
    assert report["grade"] == brief["grade"]
    assert report["evidence_ids"] == brief["evidence_ids"] == ["E001"]
    assert brief["observations"] == []
    assert load_evidence(case)[0].fetched_at == fetched
    assert before == {str(p): p.read_bytes() for p in case_dir(case).rglob("*") if p.is_file()}


@pytest.mark.parametrize(
    "skills,basis",
    [(None, "catalog_assumed"), ([], "caller_reported"), (["monitor", "aria"], "caller_reported")],
)
def test_readiness_and_plan_state_scope_without_changing_route(case, skills, basis):
    ready = readiness(available_skills=skills)
    plan = plan_next(case, category="compute", available_skills=skills)
    scope = ready["availability_scope"]
    assert scope == plan["availability_scope"]
    assert scope["basis"] == basis
    assert scope["reported_skills"] == skills
    assert scope["host_reachability"] == "unknown"
    assert "logs" not in {s["evidence_class"] for s in plan["steps"]}
    if skills is None:
        assert ready["classes"]["logs"]["available"] is True
    elif skills:
        assert ready["classes"]["logs"]["degraded"] is True
    else:
        assert ready["categories"]["compute"]["ceiling"] == "candidate"
