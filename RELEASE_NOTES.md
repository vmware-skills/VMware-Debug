## Unreleased

- Decode Log Insight timestamp_ms as explicit epoch milliseconds in event and case timelines.
- 事件及案卷时间线按明确毫秒单位读取Log Insight timestamp_ms。

Detailed report fetched_at is null for submission_time_fallback; recorded_at
and basis remain. Stored evidence and grading are unchanged. Readiness and
plans declare catalog_assumed/caller_reported scope and unknown host reachability.
[Nullable report/consumer contract](skills/vmware-debug/references/report-semantics.md).

中文：详细报告对提交时刻回退返回 fetched_at=null，保留 recorded_at/basis；原存储与
分级保持。readiness/plan 明示目录假设或调用者清单作用域及未知宿主可达性。
[可空报告与消费者契约](skills/vmware-debug/references/report-semantics-CN.md)。

## Unreleased — retained alert and host-source scope

Clarify that Aria retained alert pagination does not establish full historical
or cancellation-event coverage. A missing host tool describes this run's
access gap; environment product deployment needs separate evidence.

中文：明确 Aria 保留告警的分页无法证明完整历史或取消事件覆盖；宿主缺少工具只描述
本次访问缺口，环境产品部署需另有证据。

## Unreleased

Evidence keeps local recorded_at separately from fetched_at, with caller_reported or submission_time_fallback origin; old records keep null metadata.

中文：证据分别保存本地 recorded_at 和 fetched_at，并标记调用者报告或提交时刻回退；旧记录元数据为空。

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- No new runtime changes or GitHub release during 7–13 December. Existing incident/evidence behavior is unchanged.
- This weekly note does not announce new diagnosis coverage, integrations or backend acceptance.

### 中文

- 12 月 7–13 日没有新的运行时代码变更或 GitHub Release，既有事件与证据处理行为不变。
- 本周说明不代表新增诊断覆盖、集成能力或后端验收。
<!-- weekly-highlights:2026-12-07:end -->

## v2.4.0 — Scenario investigations, case reports and host helpers (2026-11-21)

Add two host-operated read-only investigation procedures and bilingual report guidance. Optional get_case report_view adds a sanitized ledger projection; omission preserves the old response. Report generation does not collect remote data, mutate the case, or promote its recorded grade. Bounded real read/report checks were performed; autonomous acceptance and broader failure validation remain separate. Add opt-in Python context selection, explicit connected-MCP read bindings and metadata-only in-process task accounting. These do not add MCP tools, official compatibility, distributed enforcement or measured token savings.

Validation: 543 Debug tests and 158 family smoke checks passed before release preparation. Bounded real read/report checks and in-memory failure controls are separate from autonomous collection, context/token comparisons and official MCP validation, which remain follow-up work.

中文：新增两个由宿主执行的只读调查流程及双语报告指南；get_case 可选报告视图复用账本，省略参数保持原格式。不采集远端数据、不修改案件或提升已保存等级；已做有限真机只读/报告检查，自主验收和更广失败验证分开记录。新增可选 Python 上下文选择、显式 MCP 只读绑定及仅元数据的单进程任务计数；未增加 MCP 工具，不代表官方兼容、分布式强制或已测 token 收益。

## v2.3.2 — Security documentation and Gemini extension packaging

Released 2026-11-09.

Clarify actual capability, credential, local-write and transport boundaries where applicable.
Pin documented setup/fallback tools and make credential examples owner-only before writing,
without overwriting existing files. Runtime permissions, TLS defaults and approval behavior are unchanged.
These edits do not establish a new ClawHub scan verdict.

Add the root Gemini CLI extension manifest and discovery metadata, using the existing canonical skill and exact MCP package version. No duplicate skill entrypoint is introduced.

Runtime infrastructure operations, permissions, TLS defaults and confirmation behavior are unchanged. No new vSphere/VCF 9.x or live product compatibility is claimed. ClawHub skill and bundle verdicts are checked separately after publication; documentation corrections are not a clean-scan claim.

## v2.3.3 (2026-11-10) — Split case MCP registrations

Separate case/read and evidence/run registration groups. Keep the existing server factory, per-server case-error closure, one Policy path, tool metadata/order and offline processing semantics.

Validation: existing suites, complete CLI/MCP surface comparison, structural guard checks and security scanning; exact results are retained in the private release record. Live 9.1/Supervisor, PAIS, NSX and Horizon validation is not established by synthetic tests.

中文：本轮修复和重构范围见上述说明；保留既有 Policy、审计及确认门。合成测试不代表 9.1/Supervisor、PAIS、NSX 或 Horizon 正向真机验证。

## v2.3.1 — readable Policy refusals and dependency security (2026-11-08)

* Update public author/project contact metadata to `zhouwei008@gmail.com`.

### dependency security and sandbox test stability
* Require certifi 2026.10.19 or later for MCP's HTTP/TLS dependencies (GHSA-6q48-6c7w-9gw2); the lock resolves 2026.10.23.
* The audit-isolation regression still proves its write reached only the sandbox DB; it skips the production-DB comparison when the host sandbox denies even read-only access to that DB.
* CLI policy refusals now print their reason and rule without a traceback. The audited wrapper still records exactly one `denied` row before the CLI exits with code 1.


## v2.3.0 — roles for network callers (HLD §18)

* Declares the role metadata vmware-policy ≥ 1.24.0 needs to apply **roles** to this server over HTTPS
  (HLD §18): that no tool takes a target. With an older vmware-policy nothing changes. Once an operator runs
  `vmware-audit roles enable`, a token's role decides which tools and targets it may use here; a refused call is
  audited as `denied`. See vmware-policy's README, "Roles for network callers".
* README and setup guide: one endpoint for several people or roles.

## v2.2.0 — serve MCP over HTTPS

`vmware-debug mcp` can now serve the network as well as stdio (HLD §16, via vmware-policy 1.21.0):

```bash
vmware-audit token create alice          # once per caller; shown once
vmware-debug mcp --transport https --host 0.0.0.0 --port 8443 \
    --cert server.pem --key server-key.pem --public-name mcp.example.com
```

Connect a client and manage callers (Claude Code shown; any MCP client with streamable HTTP and custom headers works):

```bash
claude mcp add --transport http vmware-debug https://mcp.example.com:8443/mcp \
    --header "Authorization: Bearer $VMWARE_MCP_TOKEN"
vmware-audit token list                  # names only
vmware-audit token revoke alice          # refused from its next request, no restart
```

* Every request needs `Authorization: Bearer <token>`; the server will not start without a token, refuses Host or
  Origin values outside `--public-name`, and checks itself (unauthenticated requests must get 401) before it
  binds. `--transport http` binds loopback only, for a TLS-terminating reverse proxy.
* Audit rows record the caller as `token:<name>` and the surface as `mcp-https`. Calls naming different targets
  run in parallel; calls naming no target run one at a time.
* stdio remains the default; the `vmware-debug-mcp` console script and `python -m` are unchanged.
* Everyone who can reach the endpoint acts with this server's account; run one endpoint per privilege level.
* Requires `vmware-policy>=1.21.0` and `mcp>=1.28`.

## v2.1.0 — offer only read tools, plus chosen write tools

`vmware-debug mcp` can now offer a subset of this server's tools (HLD §17 D-16, via vmware-policy 1.20.0):

```bash
vmware-debug mcp --expose read --allow-write close_case
```

* `--expose read` (or `VMWARE_DEBUG_MCP_EXPOSE=read`) keeps only tools annotated `readOnlyHint: true`; `--allow-write a,b`
  (or `VMWARE_DEBUG_MCP_ALLOW_WRITE`) keeps chosen write tools on top. The default is unchanged: every tool.
* A bad value, or a name that is not a write tool of this server, stops the server before it serves (exit 2).
  Flags and environment variables are not mixed; a blank flag counts as not given. Pre-2.0 names are accepted.
* This limits what clients are offered; it is not authorization. See "Limiting which tools are offered" in
  `references/setup-guide.md`, which also notes that an agent with a shell can bypass MCP, so the account itself
  must be least-privilege.
* Requires `vmware-policy>=1.20.0`.

## v2.0.0 — MCP tools renamed verb-first

Every MCP tool in the VMware skill family now follows one naming convention: the verb comes first
(`open_…`, `get_…`, `record_…`, `build_…`), followed by what it acts on. Where two skills would
otherwise expose the same name, the tool carries a domain word — here `case`, so the ledger tools read
`open_case`, `grade_case`, `record_case_gap`. 13 of this skill's 14 tools are renamed;
`list_symptom_categories` already led with its verb. Parameters, annotations, the `sensitive_params` /
`sensitive_result` declarations and behaviour are unchanged; only the names move.
`record_case_hypothesis` still reads the hypothesis ledger, writing nothing, when called without a
`statement` — its description now says so in its first sentence.

| Old name | New name |
|---|---|
| `case_close` | `close_case` |
| `case_get` | `get_case` |
| `case_grade` | `grade_case` |
| `case_hypotheses` | `record_case_hypothesis` |
| `case_knowledge` | `get_case_knowledge` |
| `case_list` | `list_cases` |
| `case_open` | `open_case` |
| `case_plan` | `plan_case` |
| `case_readiness` | `get_case_readiness` |
| `case_record_gap` | `record_case_gap` |
| `case_submit_evidence` | `submit_case_evidence` |
| `case_timeline` | `record_case_timeline` |
| `incident_timeline` | `build_incident_timeline` |

**Sibling tools are cited by their 2.0 names.** The evidence-source catalogue
(`rules/evidence_sources.yaml`), the symptom routing table, `plan_case` steps, teaching errors, and the
docs now name the other skills' tools by their new names (`get_events` → unchanged, `log_search` →
`search_logs`, `vsan_health` → `get_vsan_health`, `host_investigation_bundle` → `investigate_host`, …),
so a plan step is a tool the 2.0 servers actually register.

**CLI commands are unchanged** (`vmware-debug triage`, `vmware-debug categories`). `triage`'s audit row
records its MCP twin's name, so those rows now carry `build_incident_timeline`.

**Deny rules** in `~/.vmware/rules.yaml` written with old names keep working with vmware-policy ≥ 1.18.1 (1.18.1 carries `case_timeline` → `record_case_timeline`)
(it matches both names); `vmware-audit policy` lists any rule that now matches more.

## v1.13.2 — auth diagnosis never reads or records a secret

Docs only; no code change.

* **The auth routing said to check "config/.env"** without limiting that to whether a credential is set, and nothing
  told the agent to keep secret values out of case evidence, which is stored as submitted and kept until deleted.
  The auth route now uses the owning skill's `doctor` (it reports whether a credential is set and whether login
  works, never the value). SKILL.md and the small-model guardrails now forbid putting a password, token or `.env`
  contents into any evidence field, and forbid opening `.env` files to diagnose. Raised by ClawHub's review of
  1.13.1.

## v1.13.1 — a hypothesis is ruled out only by sources against it

Corrections to 1.13.0, from a second independent review on 2026-09-15. Each case below was reproduced on 1.13.0
and is now a test.

* **Exclusion counts sources per hypothesis.** 1.13.0 counted the two independent sources an exclusion needs
  across the whole case. One observation against H2 plus any unrelated evidence ruled H2 out, retired the gap that
  blocked H2, and promoted the case from Candidate to Probable; H1 falsified by Aria and H2 by Monitor excluded
  both. A hypothesis is now ruled out only when two independent skills falsify *that* hypothesis.
* **No registered hypotheses never grades Excluded.** With a missing ledger, or a case older than the ledger,
  "every hypothesis is ruled out" was true of an empty list, and the case was graded Excluded.
* **A contradicted hypothesis holds the case at Candidate.** Evidence against an open hypothesis that is not yet
  enough to rule it out now holds the case where a gap that could overturn it would. Without this, the stricter
  count above made a lone falsifier count for nothing, and a case kept Probable, or Confirmed, with an observation
  against a hypothesis still unanswered (third review, same day).
* **A corrupt `hypotheses.md` is a reason, not a crash.** 1.13.0 handled a missing file but let a hand-edited
  broken entry raise out of `case_grade`, including entries that are valid JSON but not a hypothesis (`[]`,
  `null`, `{}`).
* **Falsifying evidence never counts as support.** 1.13.0 took it out of the count only when an exclusion
  succeeded, so under a site rule needing three sources two falsifiers of H2 graded the case Probable.
* `case_hypotheses` loads the grading rules before registering a hypothesis, so a broken site
  `grading_rules.yaml` fails the call without writing; a retry no longer registers it twice.
* **Behaviour change:** `case_hypotheses` marks a hypothesis `refuted` by the same rule as `case_grade`. With one
  falsifying source it stays `open` or `blocked`; `refuted_by` still lists the item, and the first next step says
  how many more sources are needed. `case_grade` reasons name each contradicted hypothesis with its evidence and
  source count. A site that sets `excluded.requires_falsifying_evidence: false` never excludes, so under that
  setting a contradicted hypothesis holds its case at Candidate for as long as the contradiction stands — the
  grade reason says so instead of promising a rule-out that cannot happen.

Re-running the lab investigation of the same Aria alert on this code: the first observation against H2 held the
case at Candidate ("H2 is contradicted by E007 from 1 independent source(s)"), a second skill ruled H2 out, H3
went the same way, and the case ended **Probable** on H1, held below Confirmed by three open gaps.

## v1.13.0 — exclusion is per hypothesis

Found in a real investigation of an Aria "vCenter app health is affected" alert on 2026-09-15, then corrected
after an independent review the same day.

**Ruling out one hypothesis no longer excludes the case.** Two sources ruled out H2 (host memory reclaim) while the
leading H1 stayed open behind three gaps, and `case_grade` graded the whole case Excluded — which reads as "the
answer was ruled out". Now the case is Excluded only when every registered hypothesis is ruled out; otherwise it
is graded for what remains.

* **Only evidence that rules nothing out counts for the hypotheses still open.** Evidence records what it
  falsifies, never what it supports. The first version of this change counted the observations that ruled H2 out
  as corroboration for H1, and a hypothesis added with no evidence at all inherited Probable. Independent sources
  and decisive items for the open hypotheses are now counted only from items with an empty `falsifies`.
* A gap whose `blocks` lists only ruled-out hypotheses no longer holds the grade back; the reasons list it under
  "No longer blocking" instead of "Blocking gap(s)".
* **Behaviour change:** `case_grade` returns `hypotheses`, every registered hypothesis as `{id, status}` with
  status `open` or `excluded`. A case directory without a readable `hypotheses.md` is graded as if none were
  registered, with a reason, instead of failing.
* Re-running the same investigation after the change: H2 and H3 excluded, H1 open, **Probable** from two sources
  that rule nothing out, held below Confirmed by four open gaps.

Known and unchanged: excluding a hypothesis still needs two independent sources across the whole case, not two
that falsify that hypothesis; `case_hypotheses` marks a hypothesis refuted on a single falsifier.

## v1.12.2 — every tool call is audited, failures included

Until now no vmware-debug MCP tool wrote to `~/.vmware/audit.db`. The server said that was on
purpose — nothing here acts on a VMware target — and the case ledger stood in as the record. It
records the investigation, not the calls: in a live session case evidence was submitted with
invented fetch times, and nothing could show when the calls had really been made or which failed.

* All 14 MCP tools now go through `@vmware_tool`. Each call writes one row under the tool's own
  name; a call that raises or returns `{"error": …}` is recorded as `error`.
* `payload` (`case_submit_evidence`) and `events` (`incident_timeline`) are kept out of the row.
  The row still has the case id, source skill and tool, query, fetch time and outcome; the data
  itself is in the case folder, or with the caller.
* The CLI twins audit too: `categories` as `list_symptom_categories`, `triage` as
  `incident_timeline` — including a `triage` that fails on bad input. `version` and `mcp` still
  write no row.
* **Event text is not copied into the row.** `incident_timeline` and `case_timeline` return event
  text (`hypotheses[].sample_text`, `classification.unmatched_samples`, `rejected`), and a probe
  with `password=…` and `https://user:pass@host` in an event stored both in the row's result. Both
  tools now declare `sensitive_result`: the row keeps the call, arguments and status (a returned
  `{"error": …}` is still `error`) and records the result as `[redacted: return value declared
  sensitive]`. The other tools return ids, counts, grades and text you passed as an argument, and
  are stored after vmware-policy's credential scrubbing.
* Because the tools now pass through `guard()`, vmware-policy's rules apply to them: a `deny` rule
  naming a debug tool, or with no `operations`, refuses it; a malformed `~/.vmware/rules.yaml`
  refuses every tool (the `categories`/`triage` commands exit 1 with a traceback ending in the
  reason); the runaway guard refuses the 26th identical call within 120 s. It compares a digest of the
  arguments the tool received, not the audit row's redacted copy, so `incident_timeline` calls with
  different events are not identical — this needs vmware-policy 1.16.0, which this release requires.
  Environment-scoped rules still never match (debug has no targets), and maintenance windows never
  gate a debug tool (all are `low` risk). `references/setup-guide.md` said the opposite — that no
  policy rule applies — and is corrected.

## v1.12.1 — every CLI command declares what it reaches

Across the family, CLI reads never wrote `~/.vmware/audit.db`; they now do (`@audited`, under the
MCP tool's name). To keep that from regressing, every CLI command must declare `@guarded` (a write),
`@audited` (reaches a remote system) or `@cli_local` (reaches nothing remote), and a family gate fails
any command that declares none.

This skill's 4 CLI commands reach nothing remote; each is marked `@cli_local` with its reason.
Their behaviour does not change.

Requires `vmware-policy>=1.15.0`.

## v1.12.0 — real alert titles get a category

Eight alerts read off a lab vCenter 8.0.3 and Aria 8.18.7 were passed through `triage`, and six
came back `uncategorized`; the top hypothesis was "uncategorized" itself. Five of them were not odd
spellings of subsystems the taxonomy already had — they were subsystems it had no category for:

* **`hardware`** (tpm, attestation, ipmi, sensor, bmc) — "Host TPM attestation alarm". The catalogue
  already routed `hardware`, but the classifier could never emit it. Its plan now asks vmware-monitor
  for the host sensors and the CIM Server state that supplies them (new `host_hardware` class).
* **`licensing`** (license) — "License will soon expire", "Expired vCenter Server license". Routes to
  vmware-monitor `license_status` (which asset holds which key). An Aria alert about a vCenter license
  is built from vCenter's data, so it is not counted as a second source: licensing stays at Candidate.
* **`data_collection`** (adapter instance, not receiving data, collector group, cloud proxy) — "Objects
  are not receiving data from adapter instance". Routes to Aria's adapters, collector groups, node
  health and resources, plus vmware-monitor for whether the source vCenter is reachable. Not a bare
  "collector": vCenter's own services are named that way ("ESXi Dump Collector service") and stay
  under `platform`.
* **`auth`** now reads "password" — "Root user password expired".

Seven of the eight now classify. "Group population health is degraded" stays uncategorized on purpose:
it is a roll-up of member health and names no subsystem. Against all 427 vSphere event types the
taxonomy now reads 140 (was 124): 14 licensing and 2 password events, and no type changed its first
category. The keyword table is at 100, the cap its padding test allows — the next category will have
to argue for moving it.

**`case_readiness` recognises vmware-aiops.** It used to land in `unrecognised_skills` although routing
sent power_lifecycle cases to it. A new `vm_operations` class lists `vm_list_snapshots` only. AIops's
cluster summary and investigation bundles call vmware-monitor's code and would have counted monitor's
data as a second source; `vm_task_status` needs a task id a plan does not have, and called with a VM
name it answers "gone" with no error. With monitor and aiops, power_lifecycle now reaches Probable;
data_collection reaches Probable with monitor and aria.

## v1.11.4 — concurrent writers stop losing case entries

Two agents on one case — a supported setup, since `OPS_HOME` can point at a shared folder — lost
entries: six processes writing 150 gaps and hypotheses each kept 157 of 900 gaps and handed out
duplicate hypothesis ids. Ledger writes are now serialised by a per-case lock (`.ledger.lock`
in the case folder), and each write lands atomically. Versions up to and including 1.11.3 do not
take the lock, so **every machine that shares an `OPS_HOME` needs this version** — one older
writer on the share can still lose entries.

The manifests advertised 2 tools (14 are registered), and the docs called the case-ledger writes
read-only. Both are corrected, and the docs now say that case data is sensitive, owner-only, and
kept until you delete the case folder.

**OpenClaw hid this skill unless `vmware-debug` was on PATH.** `metadata.openclaw.requires` was
only `bins: ["vmware-debug"]` — there was no `requires.config` or `requires.env`, unlike most of the
family. OpenClaw hides a skill whose required binary is missing, and a plugin install runs the
server through uvx, which never puts `vmware-debug` on PATH, so there the skill was "needs setup / not
visible to the model" (requirement semantics verified on OpenClaw 2026.6.35). `requires` is now
`anyBins: ["vmware-debug", "uvx"]`; `optional.env` is unchanged, and the placeholder
`primaryEnv: "NONE"` is gone.

**Install commands in the skill pin this release.** ClawHub reviews SKILL.md and references/,
not the package they install, so an unpinned `uv tool install` vouched for code nobody reviewed.
Every install command for this package in the skill now names this version.

## v1.11.3 — 398 tests never ran


**`tests/__init__.py` was missing, and the whole suite -- 398 tests -- failed at
collection.** `tests/eval/` and `tests/eval/regression/` were already packages,
so `from tests.eval.regression._vsphere_event_vocabulary import ...` resolved
only where the namespace-package fallback happened to work. It did not on
Windows. One file.

**The suite now runs on a cp936 machine.** Round 3 of the VCF 9 field testing ran
on Windows Server 2025 with locale cp936. Across the family four repos' suites --
1687 tests -- never executed at all, dying at collection reading our own UTF-8
sources, and 101 more failed the same way. Most of those were the tests that
verify the destructive-operation guardrails: the guardrails were fine, the tests
that check them could not open a file. On the UTF-8 CI every one of them was
green. A security test that cannot run is not a security test.

Every text read and write here names its encoding now, `tests/` included -- the
previous round fixed only the package, which is why this came back. A gate in
`family_smoke` scans both trees by AST, and the whole family's suites were re-run
under an ASCII locale to confirm: 15 of 15 green, from 1 of 15.

**`--help` no longer dies on a console that cannot encode it.** On any console
whose encoding cannot carry the characters in our own help text, `--help` exited
with a `UnicodeEncodeError` traceback -- unavailable exactly on the machines
where it is most needed. Four repos were affected; the handler is now relaxed in
all fifteen so a glyph degrades instead of killing the command.

**Unknown tool arguments are refused instead of dropped.** The schema declared
`additionalProperties: false` and the runtime accepted them anyway, so a filter
argument whose name a model guessed wrong returned the *unfiltered* result with
nothing to indicate anything had been discarded. Fixed in vmware-policy 1.12.0
and in force here.

Requires vmware-policy 1.12.0.

## v1.11.2 — the resolver hijack, the discarded event identifier, and a parameter that did nothing

Three findings from the 2026-08-30 real-hardware re-test. 

**Importing this package no longer disables another skill's policy rules.**
`vmware_debug.mcp_server.server` registered a `vmware_policy` environment
resolver at import time, answering `local` for every target it was asked about.
That slot is process-global — one function for every skill in the interpreter —
so in an MCP host that loads several of these skills, importing vmware-debug
replaced whatever a sibling had installed and every one of that sibling's targets
began resolving to `local`. A rule scoped to `environments: [production]` then
matches nothing, and denies nothing. The re-test measured a rule going DENY to
ALLOW that way.

The registration is gone rather than moved. The old note here argued it sat at
import so `build_server()` would not re-register a constant; that answered the
wrong question, since re-registering costs nothing and registering at all costs a
sibling its rules. vmware-debug has no target config and no connection, so
`resolve_environment`'s documented default — unlabeled, matching no
environment-scoped rule — is the honest answer.

**`case_plan(max_steps=...)` now reaches the planner.** The MCP tool declared the
parameter and called `api.plan()` without it, so every plan came back at 6 steps
however many were asked for, while the ops layer has always honoured the cap and
a storage case has fourteen reachable tools. The result's own note ended with
"pass a larger max_steps to see them" — advice to do the one thing that could not
work. Values below 1 are now refused rather than obeyed: `[:0]` returns an empty
plan, which reads as "nothing left to fetch", and `[:-3]` silently drops the last
three steps. The default now comes from one constant instead of being typed out
at three layers.

**Symptom classification reads the event's own identifier.** `normalize_event`
has always preserved `event_type` / `eventTypeId` in `fields`, and the classifier
read only the prose. Modern vSphere sends most events as `EventEx`, where the
message is generic boilerplate ("Issue detected on esx01") and the whole identity
is a string like `esx.problem.scsi.device.io.latency.high` — which names its
subsystem outright. vmware-monitor hit this on real hardware and fixed it on its
side; vmware-debug had the same defect on the receiving side. camelCase and
punctuation are split so a two-word keyword can reach an identifier
(`HostShutdownEvent` becomes `host shutdown`); nothing here decides a category,
it only makes an existing keyword reachable.

**On the unclassified share: measured, explained, and not inflated.** Against
pyVmomi's registry of all 427 vSphere event types the taxonomy reads 124 and
misses 303, and the misses are not subsystems it lacks. They are events whose
subsystem already has a category, spelled the way a server records a fact rather
than the way an operator describes a symptom: `VmPoweredOnEvent` against "power
on", `HostCnxFailedTimeoutEvent` against "connection lost", `DasHostFailedEvent`
against "high availability", `VmMigratedEvent` against "vmotion". No keywords were
added. Sixty more phrases would close today's list and lose on the next vSphere
release, which is what a hand-maintained vocabulary does — so the taxonomy is
unchanged, the finding is recorded as a regression test with the corpus and the
named examples, and a test fails if the phrase list is later padded.

Reading the identifier is worth exactly one type out of 427 on this corpus,
because for a classic event the message and the class name say the same words.
That number is pinned too, so no coverage claim can be borrowed from it. The
value is on `EventEx`, which a list of class names cannot represent.

What did change is the advice. The coverage note told the reader that unmatched
events might "name a subsystem this taxonomy does not know" and to go find that
subsystem's read tools — a false premise followed by a wasted call. It now names
the actual mechanism, says to pass `event_type`, and says to force the category
with `case_plan(category=...)` when you already believe you know it.

The re-test also reported a missing `causal_chains` key "which the docs imply".
No document in this repository promises one, and `incident_timeline`'s RETURNS
list is accurate. Rather than invent a key or simply reply that the claim is
wrong, the checkable form of the concern is now a test: whatever the docstring
lists, the tool returns, and whatever the tool returns, the docstring lists.


## v1.11.1 — the schema an agent reads now carries the descriptions

Parameter descriptions reach the JSON schema for the first time. An MCP client
sees the schema, not the docstring, and this repo's coverage of `description`
and `additionalProperties` was 0% — while nearly every parameter was already
described in an `Args:` block no client ever receives.

Measured on a real VCF 9.1 estate, the gap produced a silent failure with no
error at any stage: a parameter name guessed wrong is discarded and the tool
returns the full unfiltered result; a value guessed wrong (`power_state=
"running"`) returns 0 rows where there were 11.

vmware-policy 1.10.0's `describe_tool_parameters` copies what is already
written, so the docstring is now load-bearing and the two cannot drift apart. It
removes the `Args:` block from the description once copied — both travel in
every `tools/list` response, so leaving it bills the same sentences twice
against the manifest's token budget. `additionalProperties` is closed: an open
schema is room for a model to invent arguments that are then silently
discarded, which is the other half of the same failure.

**The `vmware-policy` floor moves to >=1.10.0.** Older releases have no
`describe_tool_parameters`, and resolving one gives an ImportError at server
start rather than a missing feature.


## v1.11.0 — the correlation engine, on a real incident

A tester fed the investigation layer a genuine failure: on 08-03 at 05:49, four
ESXi hosts went `EnteringMaintenanceMode` → `EnteredMaintenanceMode` →
`HostShutdown` → `HostConnectionLost` → `HostSyncFailed` ×24 within 32 seconds,
and never came back. 3,818 real vCenter events over 40 days, pulled per this
skill's own envelope documentation. The case-management layer held up. The
correlation engine — the thing this skill is named for — did not.

**80% of events were `uncategorized`, and the headline conclusion was "cannot
classify, widen your search window".** The classification table's
`power_lifecycle` keywords were all VM-centric (`power on`/`power off`, `vmx`,
`ovf`, `clone`, `snapshot`); nothing covered host maintenance mode or host
shutdown, and `"Shut down of esxi05"` does not match `"power off"`. There is now
a `host_lifecycle` category — a separate category rather than more keywords,
because it is a separate investigation, routed to monitor + logs + harden (a
host that left service on cue was usually told to). `classification_coverage()`
reports what went unread in every result, and above ~25% it reaches
`next_checks`. The "widen the window" remedy is gone: the window was already 40
days, and widening makes the incident *less* findable.

**The only spike detected was the day the hosts came back up.**
`_auto_bin_seconds` was `span/30`, so a 29-day window gave 23.2-hour buckets;
the incident hour was the second-busiest in the dataset and absent from the
spike list, while `--bin-seconds 3600` found it at z=8.25. Binning now chooses
by event *density*, from a floor of 4 events per bin that is derived rather than
tuned: spikes flag at mean+2σ, and a count only exceeds twice its mean once the
mean reaches 4. The chosen width, how it was chosen, and the bin count are
reported.

**The same incident described five ways routed five different ways** — decided
by an incidental noun, with the most accurate description routing nowhere.
Categories are now ranked by matched-keyword length, so a long phrase beats a
stray word, and the losing categories are named.

Also fixed: `case_timeline`'s payload contract was undocumented and its MCP
parameter type refused the array shape the docstring implied; pure-Chinese
summaries collapsed to one `case_id` per second, with a collision message that
was false; and skill names were compared as raw strings, so `monitor` and
`vmware-monitor` counted as two independent evidence sources — buying *Probable*
out of orthography, in the layer built to prevent exactly that.

## v1.10.0 — the knowledge layer is implemented, not just described

v1.9.0 shipped the investigation layer with `applies_to` documented as the thing
that makes a knowledge entry decisive. Nothing parsed a knowledge file and
nothing checked applicability. Any file at all under the knowledge root raised
the reported ceiling, and anything labelled `knowledge-kb` counted as decisive.
The route to a wrong Confirmed that the design was written to close was open the
whole time, and the metric said zero only because no fixture walked it.

`case_knowledge` (the 14th tool) answers the first question anyone mounting a
library asks — which formats are taken — without them reading a design document:

    .md .markdown   YAML front-matter between --- fences, body below (preferred)
    .yaml .yml      the whole file is one entry
    .json           one entry per file
    .jsonl          one JSON object per line (what ticketing systems export)
    .csv .tsv       one entry per row; dotted columns for nested constraints
    .txt .log       a sibling <name>.yaml carries the metadata

PDF, DOCX, PPTX and HTML are named as needing conversion rather than ignored,
and a file that cannot be parsed is reported rather than skipped.

**An entry is decisive only if its own `applies_to` was checked against the
case's recorded versions and passed.** Three things follow, each found by
reviewing the version before it:

* Knowledge evidence must say WHICH entry it is. "Some applicable entry is
  mounted somewhere" is a different claim from "this one applies", and the first
  version accepted it — an agent citing the entry written for 9.x could confirm
  a case about 8.0.3 as long as an unrelated entry happened to match.
* A constraint the case scope cannot answer is not a match. Silence is not a
  pass; reading it as one is how an entry for different hardware ends a case.
* **A constraint the checker cannot evaluate is not a pass either.** The first
  version understood product, build, driver and firmware and treated every other
  key as satisfied, so `build` without a `product`, a `hardware_model` list, and
  an outright typo all came back decisive. Unknown and satisfied must never be
  the same answer.

Given two entries that read identically — one for `>=8.0, <9.0`, one for
`>=9.0` — a case scoped to vSphere 8.0.3 now reaches Confirmed citing the first
and stays at Probable citing the second, naming the range that excluded it.

## v1.9.0 — the investigation layer: 2 tools become 13

Correlating events answers "what happened together". A case answers "what do we
believe, on what evidence, and what is still missing" — and keeps answering it
across sessions and across people. The case folder is the deliverable: everything
but the index is plain text, so a customer can take it away and audit how a
conclusion was reached with none of this installed.

Eleven new tools implement the eight-step evidence loop:

    case_open · case_readiness · case_plan · case_hypotheses
    case_submit_evidence · case_record_gap · case_timeline
    case_grade · case_close · case_list · case_get

**You cannot state a conclusion level.** `case_grade` has no parameter for one;
the grade is recomputed from the ledger on every call. That is vmware-harden
v1.9.0's lesson applied before the fact rather than after: any route left open
for a program to announce its own verdict gets used.

**Recording a gap is free.** A missing confirmation caps the grade; only a gap
that could *overturn* a hypothesis holds a case at Candidate. If writing down
what you could not get cost two grades, the cheapest move would be not writing
it down — and the gap ledger is the one thing here that must never have a
cheaper alternative.

**A reference to an unregistered hypothesis is refused, not ignored.** A
dangling id used to block nothing and falsify nothing, quietly reporting a
stronger case than the investigator had.

**On a stock install the ceiling is Probable**, and every tool that can reach it
says so. Confirmed needs a decisive source — a direct hardware diagnostic, a
version-checked knowledge-base entry, or a vendor SR — and this family has no
hardware-diagnostic channel and ships no knowledge library. Mount one under
$OPS_HOME/knowledge/ and the ceiling rises on its own; it is measured, not
asserted.

Routing lives in `rules/evidence_sources.yaml` rather than in a prompt, and
family_smoke checks every tool it names against the live MCP registries of all
fifteen skills — so routing that points at a tool nobody exposes fails a gate
instead of becoming advice an agent follows into a failure.

Design section 7's four metrics ship as checks that can go red: wrong-Confirmed
rate (must be zero), key-evidence recall, time-to-first-useful-evidence, and
next-step actionability. Mutation-testing them found `confirmed.requires` in the
rules file was never read — a knob wired to nothing, in a file customers are
expected to audit. It is load-bearing now, and an unrecognised value is refused
rather than silently ignored.

Verified end to end against a live vCenter 8.0.3: real alarms and events
submitted, six events correlated into a timeline, and the case closed at
Probable with its open gap named.

## v1.8.9 — two wrong numbers: the server's own version, and the advertised tool count

Both defects were invisible to the test suites and both were user-facing.

- **The MCP server reported the SDK's version as its own.** `FastMCP` accepts no
  `version` argument and leaves the lowlevel server's at `None`; with it `None`
  the SDK answers `initialize` with its OWN version. Every skill in the family
  therefore told its client it was mcp 1.29.1 — a number that exists for no
  package here, and one that would change with an SDK bump and no code change of
  ours. Verified end to end rather than by reading: unset the field and a probe
  server reports the installed SDK's version; set it and it reports ours.

Also new: this repo is installable as a Claude Code plugin
(`/plugin install vmware-debug@vmware-skills`). The skill and its MCP server arrive in
one step; nothing is duplicated, the manifest points at the existing `skills/`
tree. family_smoke gained three gates — the server's reported version, the plugin
manifest's agreement with pyproject, and the advertised tool count against the
live registration.

## v1.8.8 — moved to vmware-skills org + MCP Registry namespace io.github.vmware-skills/vmware-debug

Repo transferred from github.com/zw008 to github.com/vmware-skills (redirects preserve old links).
MCP Registry server renamed to `io.github.vmware-skills/*`; the old `io.github.zw008/*` entry is deprecated.
All in-repo links updated. No functional code change on this line beyond the org move.

## v1.8.7 (2026-07-21) — the skill-level read-only switch is removed; read/write authorization is the vCenter account's job (RBAC)

### Removed: `VMWARE_READ_ONLY` / `read_only:` — give the agent a read-only service account instead

The skill-level read-only switch is gone. It was enforced only on the MCP tool
registry, and any agent with a shell (every SKILL.md grants `allowed-tools: Bash`)
could reach the same change one CLI command away — so it withheld the *tool*, not
the *capability*. It was never a real boundary.

To run an agent read-only, give it a **read-only vCenter/NSX service account
(RBAC)**. Writes are then refused at the platform, un-bypassably, regardless of
surface or shell — the one place read/write control cannot be stepped around. A
config still carrying `read_only: true` is ignored, with a one-time warning that
names the replacement (no silent behavior change).

### Removed: approval tiers and the declared-environment gate (via vmware-policy)

The graduated-autonomy approval tiers (`confirm`/`dual`/`review`) and the "declare
an environment or be refused" baseline are removed — they only ever fired on the
rarest configuration while carrying the family's most complex machinery. Opt-in
`deny` rules and the maintenance window remain, and apply identically wherever a
tool runs.

### Added: offline / air-gapped install docs

The README now covers installing from source without editable mode (for older
`pip`) and building wheels to carry onto an air-gapped host — the modern PEP 517
layout has no `setup.py` by design, which is expected, not a missing file.

This release also carries the accumulated fixes staged since 1.8.5.

## v1.8.5 (2026-07-20) — the two fixes v1.8.4 announced now actually work

Four adversarial reviews of v1.8.4 found that both of its headline fixes were
incomplete in ways the release notes did not reflect. This release makes them
real. If you are on 1.8.4, this is the one to take.

### Fixed — a failure that was *returned* was still audited as a success

vmware-policy 1.8.4 added `report_tool_failure()` for tools that catch an
exception and return an error payload instead of raising. **No skill called it.**

Every string-returning tool therefore kept doing exactly what 1.8.4 said it had
stopped doing: writing `status=ok` to `~/.vmware/audit.db` for an operation that
failed, recording an undo token for a change that never happened, and telling the
circuit breaker the call succeeded so repeated failures never tripped it.

The surface this covered is not marginal:

| Skill | What was mis-audited |
|---|---|
| vmware-aiops | 25 of 49 tools, including **every undo-bearing write** — a failed `vm_power_on` left an undo token saying "power it back off" |
| vmware-avi | all 28 tools, including `vs_toggle` and `ako_restart` |
| vmware-storage | all 4 write tools |
| vmware-nsx | the 5 delete tools |

vmware-avi is worth calling out: before 1.8.4 its exceptions propagated and the
audit was correct. 1.8.4 caught them and returned a string, so **that release made
its audit trail worse than it had been.**

Skills whose tools already return dict payloads (vmware-monitor, vmware-vks,
vmware-aria, vmware-log-insight, vmware-harden, vmware-debug, vmware-pilot) were
already detected correctly. They gained a test proving it rather than a redundant
call.

### Fixed — narrowing `OSError` did not close the leak it was meant to close

1.8.4 narrowed the `_safe_error` passthrough because bare `OSError` let TLS and
DNS failures reach the agent with hostnames and certificate subjects in them.
That narrowing had no effect on the error it was written for:

```
ssl.SSLCertVerificationError → ssl.SSLError → OSError, ValueError
```

`ValueError` has been on every allowlist since long before 1.8.4, so a
certificate failure kept passing through — the commonest self-signed-certificate
failure in this family, carrying the hostname it was checked against. An
allowlist structurally cannot express "not this one".

Where `ssl.SSLError` can actually surface — the pyVmomi skills — it is now
reduced *ahead* of the allowlist. In the httpx skills TLS arrives wrapped as
`httpx.ConnectError`, and in vmware-avi as `requests.exceptions.SSLError`, so the
guard cannot fire there; in those skills the leak was the raw exception
interpolated into an already-allowlisted `*ApiError`, and that is now authored
text naming the config target and `verify_ssl` instead of the exception.

The missing-password error — this family's most common first-run failure, whose
entire remedy is the environment variable name it carries — keeps its message
through a narrow `ConfigError(OSError)` rather than the base class. Connection
failures are translated at the connection layer into an authored remedy that
names the target and the setting to change, with the raw detail left on
`__cause__` for the server log.

### Also fixed

- **vmware-vks**: the quickstart documented a password variable the code never
  reads — following `README.md` verbatim produced "Password not found". Five
  places, plus six references to a `doctor` command this CLI has never had, two
  descriptions promising fields the tools do not return, and eight teaching
  messages that `RuntimeError` was masking.
- **vmware-nsx**: an error cited `--route-advertisement`; the flag is `--advertise`.
- **vmware-pilot**: `get_workflow_status` told the model to call `approve` — a
  tool the read-only gate withholds — as the required next step; and a hint
  pointed at a filename that could never appear in that message.
- **vmware-aiops**: `vm_task_status` polling a *failed task* returned
  `{"state": "error", "error": ...}` from a successful read, which the new
  detection read as the call itself failing. The field is now `task_error`.
  **This is a breaking change for anything parsing that payload.**
- Several remedies that were still being cut by the 300-character cap the 1.8.4
  notes claimed to have addressed.

### Known and not fixed

`ConnectionError` remains one type from two sources in several skills — a
skill's own authored message and urllib3's `HTTPSConnectionPool(host=..., port=...)`
share it, and an allowlist cannot separate them. vmware-vks is converted; the
rest need their own domain type and are deferred rather than half-done.

## v1.8.4 (2026-07-20) — errors that teach, and tool descriptions a small model can route from

A capability eval was rolled out across the family and asked two open questions:
when a call fails, is the model told enough to fix it, and can it pick the right
tool from the description alone? Both answers were worse than anyone thought, and
in several places the reason was that the measurement was looking somewhere other
than where the model reads.

### Fixed — teaching messages were being discarded on the way to the agent

`_safe_error` reduces unrecognised exceptions to `"<Class>: operation failed."`
so raw API text, credentials in URLs and internal paths cannot reach an agent.
Its allowlist held only the builtin validation errors — so this skill's **own**
domain exceptions, the ones that exist precisely to carry a corrected next step,
had their messages replaced by their class names.

The effect was invisible from the CLI, which prints those messages in full.

The worst case was shared by nine skills: `config.py` raises exactly one
`OSError`, the missing-password error, whose entire remedy is the environment
variable name it names. An agent hitting an unconfigured target received
`OSError: operation failed.` and had nothing to act on. That is the family's most
common first-run failure, and it landed one release after the documented variable
names were corrected — so the message that would have unstuck the operator was
the one being thrown away.

The rule is now the property it always meant: **every exception this skill raises
on purpose passes through**, and only genuinely unplanned ones are reduced.
`RuntimeError` stays reduced — it is the generic catch-all and in several skills
carries raw upstream text.

### Fixed — error messages now carry the correction

Every message that reported a failure without saying how to recover was
rewritten: it names the offending value, gives an imperative remedy, and names
something concrete to act on — a tool that exists, a real CLI command, a config
file, an environment variable. Recovery becomes an instruction-following problem
rather than an inference one, which is what a weak model can still do.

Three classes of defect surfaced while doing it:

- **Remedies that were never delivered.** `_safe_error` truncates with no
  ellipsis, so a message longer than the cap loses its closing sentence
  silently. One message had been shipping at 396 characters against a 300-char
  cap — its remedy had never once reached an agent. Messages now lead with the
  remedy so a long interpolated value truncates the expendable detail instead.
- **Commands that do not exist.** One skill's error hints named a `doctor`
  subcommand it does not have.
- **Tools that do not exist.** A tool description pointed at two sibling-skill
  tools that had been renamed, and another named a tool that had moved to a
  different skill entirely.

### Improved — tool descriptions state when to use them and what to call next

The description is the API for a small model: an unstated routing rule is a
routing rule that does not exist, and a tool with no stated next hop is one the
model stops at. Descriptions now say when to prefer this tool over a sibling,
what shape comes back, the caveat that bites, and which tool to call after.

**Manifest size did not grow.** Descriptions load into every session, so the
routing clauses were paid for by cutting duplicated reference material —
repeated boilerplate, examples that restated the parameter list, and prose
copies of the pagination contract.

### Note

Every tool and CLI command named anywhere in this release was verified against
the live MCP registry and the live command tree, not against documentation.

## v1.8.3 (2026-07-20) — credentials resolve as a pair; documented env vars now exist

### Changed — version alignment

No functional change in this skill. The family release adds an env-var override for the per-target username in the credential-bearing skills; this package has no per-target credentials.

## v1.8.2 (2026-07-20) — the MCP server moves into the package namespace

### Fixed — co-installing two skills broke all but the last one

Every skill shipped its MCP server as a **top-level `mcp_server` package**. Python
has one top-level namespace, so installing any two of them into one environment let
the second overwrite the first — silently, with no error and no warning.

    uv tool install vmware-aiops   ->  49 tools   (correct)
    uv pip  install vmware-aiops   ->  27 tools   (Monitor's read-only server)

vmware-aiops depends on vmware-monitor, so this was not an edge case: **every pip
install hit it**, and the operator got 27 read-only tools where 49 were expected,
with all 35 write tools missing. Docker images, shared MCP hosts and CI runners that
install more than one skill were affected the same way.

The server now lives at `vmware_<skill>/mcp_server/`, a name only this package can
claim. Introduced 2026-02-26; it survived 70 releases because every test ran against
a single package in its own repo, where the local directory shadows site-packages —
the conflict was invisible by construction.

**Migration.** Console scripts are unchanged: `vmware-<skill>` and
`vmware-<skill>-mcp` work exactly as before, as does `"command": "vmware-<skill>",
"args": ["mcp"]` in an MCP client config. Only a direct `python -m mcp_server`
breaks; use `python -m vmware_<skill>.mcp_server`.

### Added — `references/agent-guardrails.md` in every skill

The operating rules for local and small models (Llama 3.3 70B, Qwen, Mistral via
Goose / Ollama / OpenShift AI) existed in two skills. They now ship in all 13, each
with its own tool counts and failure modes, and are linked from every SKILL.md.

### Changed — Python floor is 3.10 across the family

vmware-debug and vmware-log-insight demanded 3.11 on the grounds that FastMCP schema
reflection was unreliable on 3.10. That was the symptom of PEP 604 `X | None` in the
server's own signatures, fixed in 1.8.0. 3.10 was verified end to end on 2026-07-19 —
every tool's schema built, zero failures — so the stricter floor was rejecting a
version that works.

## v1.8.1 (2026-07-19) — read-only mode reaches the surfaces that teach it

v1.8.0 put read-only mode in the code and documented it in the README only.
Every other layer was empty, and each serves a different reader: SKILL.md is what
the agent loads, setup-guide is what an operator reads while configuring, `doctor`
is where they verify it took. The gap had two concrete costs.

An agent read SKILL.md, called a write tool the gate had withheld, and got nothing
back — with no way to learn that the absence was a deliberate lockdown rather than
a fault. It reads as a broken tool, so the model retries or hunts for a workaround.

An operator who set the switch had no way to confirm it. The only signal was a line
in the MCP server's start-up log.

### Added — the feature is now documented where each reader looks

SKILL.md, setup-guide and capabilities now cover read-only mode. Both tools here
are reads, so nothing is withheld — the gate instead verifies that at start-up
rather than taking this documentation's word for it. Env vars are the only switch;
this package has no config file.

## v1.8.0 (2026-07-18) — read-only mode, working policy defaults, declared environments

Family release driven by [VMware-AIops#31](https://github.com/vmware-skills/VMware-AIops/issues/31),
where an operator running Llama 3.3 70B (Goose / OpenShift AI, on-prem H100) had to
hand-write 17 prompt guardrails to make tool calling reliable. A prompt is advisory — a
model can ignore it. Every guardrail that could move into the harness has.

### Added
- **Read-only mode.** Set `VMWARE_READ_ONLY=true` (or the per-skill
  `VMWARE_DEBUG_READ_ONLY`) and every write tool is removed from the MCP registry at
  start-up. `list_tools()` never offers them, so the model cannot call what it cannot
  see. **Off by default** — nothing changes unless you turn it on. Fail-closed: if the
  mode is requested but cannot be guaranteed, the server refuses to start rather than
  running open. **vmware-debug has no `config.yaml`, so the environment variables are the
  only switch** — precedence is per-skill env → family env → off. Both tools are `[READ]`,
  so the gate withholds nothing here; its empty result *is* the assertion.
- **`environment:` scoping for policy rules.** Policy rules now scope by the environment
  a target declares (production / staging / lab). Skills that connect to a VMware estate
  declare it per target in their own `config.yaml`; vmware-debug connects to nothing and
  has no config, so it reports a constant `local`.

### Added — list results now state whether they are complete

Every `[READ]` list tool returns the family envelope instead of a bare array:

    {"items": [...], "returned": 50, "limit": 50, "total": 213,
     "truncated": true, "hint": "Showing 50 of 213. Raise limit or narrow the query..."}

This closes the reported failure where long responses were summarised as "no data
returned": a bare list gives a model no way to tell a complete answer from page one, so
it guessed. `truncated: false` now positively states completeness — including when
`items` is empty, which means "checked, found none", not "the call failed".

- **1 tool(s) converted** across ops, MCP and CLI. The routing table is a fixed constant, so `total` is exact and `truncated` is always
  false — there is no page two to go looking for.

### Changed — migration, read this
- **Approval tiers now actually run.** They shipped in v1.6.0 but the engine only ever
  read `~/.vmware/rules.yaml`, and a fresh install has no such file — so every deny rule,
  maintenance window and approval tier had been inert on every install that never
  hand-authored one. A packaged baseline now loads when you have written no rules of your
  own. Writes at medium risk and above are stamped with their tier in the audit log;
  irreversible work and guest execution against a target declared `production` require a
  named approver via `VMWARE_AUDIT_APPROVED_BY`.
- **`environment:` will become required for writes — but not here.** Across the family, a
  state-changing operation against a target that declares no `environment:` still runs and
  logs a warning, and **the next major release refuses it**. vmware-debug ships no tool
  above read risk, holds no credentials and makes no network calls, so there is nothing to
  migrate — it reports a constant `local` and the upgrade is a no-op for this package.
  Read-only operations are never affected, in this release or the next. Check what applies
  to your write-capable siblings before upgrading:
  `vmware-audit policy --operation vm_delete --env <env>`.

### Fixed
- **Policy glob patterns with a leading wildcard silently matched nothing.** A rule written
  `operations: ["*_delete"]` parsed fine, read correctly, and never fired — only a trailing
  `*` was honoured. Now full glob matching, for operations and environments alike.

### Notes
- Requires `vmware-policy>=1.8.0`; publish that package first.
- `vmware-audit policy` reports which rules are in force and where they came from —
  including the case where your rules file exists but failed to parse, which previously
  looked identical to "policy is working".

## v1.6.1 (2026-06-24) — initial release

First release of **vmware-debug**: the read-only diagnostic brain of the VMware
skill family. You bring the symptom; it runs the investigation, correlates
events from the other skills into one timeline, ranks root-cause hypotheses, and
routes remediation to vmware-aiops / vmware-pilot. It never writes and never
executes fixes (advisor/executor split, mirroring vmware-harden → vmware-pilot).

### Added
- **2 read-only MCP tools**: `incident_timeline` (correlate pre-fetched events
  into a timeline + z-score spikes + ranked hypotheses + next-check ideas) and
  `list_symptom_categories` (the symptom→skill routing catalogue).
- **Unified event envelope** + tolerant normalizer so debug stays source-agnostic
  with zero runtime dependency on the other skill packages — the agent fans out
  to each skill's read tools and feeds events here (avoids cross-skill coupling,
  踩坑 #21/#32).
- **Pure correlation engine** (timeline merge, time-binning, spike detection,
  hypothesis ranking, symptom routing) — fully unit-tested offline.
- **Typer CLI**: `triage`, `categories`, `version`, `mcp`. The `mcp` entry point
  needs no network at startup (proxy-safe, 踩坑 #25).
- SKILL.md + references (event-envelope contract, symptom routing, playbooks).

### Notes
- Read-only by construction; remediation is routed, never executed.
- `parse_timestamp` rejects implausible/garbage timestamps loudly rather than
  silently landing at the epoch.
