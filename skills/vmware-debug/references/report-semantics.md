# Public report time and availability semantics

## Nullable report retrieval time

`get_case(report_view="operator" | "investigation")` retains report schema
version 1. Each observation's `fetched_at` is nullable. When
`fetched_at_basis=submission_time_fallback`, the public report returns `fetched_at: null` and
keeps `recorded_at` as local submission time. Never label that submission time
as a fetch time, even with an approximation sign. Retrieval time is unrecorded.

For `caller_reported`, the supplied `fetched_at` remains visible as a caller's
claim, not an independently verified timestamp. Legacy records without basis
retain their original value and null provenance; do not infer its clock or
verification. `recorded_at` can also be null in older evidence. Brief contains
IDs and grade but no observation bodies.

This corrects the public report projection only. Stored evidence, required
stored fetched_at, submission inputs, loading, IDs and grading are unchanged.
Consumers that assumed report fetched_at is always a string must accept null
and display retrieval unknown; use recorded_at only with a submission label.
No source fetch time is reconstructed from submission time. Source-call ranges
can be quoted only when an actual source or host receipt supplied them.

## Declared availability scope

Both `get_case_readiness` and `plan_case` return `availability_scope`:

| Field | Meaning |
| --- | --- |
| `basis` | `catalog_assumed` when available_skills was omitted; otherwise `caller_reported`. |
| `reported_skills` | Null for catalogue mode; the explicit supplied list otherwise, including an empty list. |
| `host_reachability` | `unknown`: neither catalogue nor caller list performs a live host probe. |

Existing per-class `available`, categories, ceilings and route/source counts
are evaluated under this declared scope. Catalogue availability is not proof
that a tool is connected to the current host. A reported list is not verified
installation, deployment, permission or health. Existing degraded alternatives
remain distinct from the primary source. Compute still requires virtualization
state and metrics/anomalies; no log source is added to its required classes.

For LI scope questions, use bounded inventory plus the exposed host tool
manifest: configured LI with no exposed LI tool means unavailable here; no
deployment evidence means deployment unknown; an exposed LI tool establishes
only the callable surface until a read verifies more. Silence does not test
these statements. Use the targeted follow-up fixtures rather than another
full infrastructure investigation to test this metadata interpretation.
