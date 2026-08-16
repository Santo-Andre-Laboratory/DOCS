#!/usr/bin/env python3
"""Generate doc-drift-audit run folder: memory-register candidates + evidence-closure candidate.

Hashing: sha256 over JCS-style canonical JSON (RFC 8785 subset: sorted keys,
no insignificant whitespace, UTF-8). No floats are used in these records.
"""
import hashlib
import json
import os

ROOT = "/home/ubuntu/repos/DOCS"
RUN_ID = "DDA-2026-08-16-01"
RUN_DIR = os.path.join(ROOT, "runs", "2026-08-16", "doc-drift-audit", RUN_ID)
WHO = "devin_session:8203f7d2c9be4fff844e93ceb865c910"
NOW = "2026-08-16T23:20:00Z"

FINDINGS = [
    {
        "id": "D1",
        "slug": "stale_runnable_snapshot",
        "severity": "high",
        "state": "confirmed",
        "title": "CURRENT_RUNNABLE_PROCESSES.md lists deprecated activate.devin_session.v1 as runnable and omits activate.route_to_devin.v1",
        "drift_class": "doc_references_deprecated_process",
        "docs": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:333-345",
        ],
        "contradicts": [
            "09_processes/lab/PROCESS_CATALOG.md:275-277 (route-to-devin.v1 active)",
            "09_processes/lab/PROCESS_CATALOG.md:321-327 (devin_session.v1 deprecated, do not activate)",
        ],
        "evidence": [
            "CURRENT_RUNNABLE_PROCESSES.md:344 lists `activate.devin_session.v1` under 'Runnable Now' with status active",
            "grep of the same file finds no occurrence of `activate.route_to_devin.v1`",
            "snapshot header claims 'Generated at: 2026-06-21T17:00:00Z'; no regeneration tooling is present in this repo",
        ],
        "requested_action": "regenerate or annotate the snapshot from PROCESS_CATALOG.md + readiness checks; do not hand-edit",
    },
    {
        "id": "D2",
        "slug": "lab_log_single_ledger_contradiction",
        "severity": "high",
        "state": "confirmed",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md declares public.lab_log the single ledger while the same doc and root doctrine declare public.logline_acts",
        "drift_class": "internal_contradiction_and_stale_term",
        "docs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:10",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:16",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:21",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:348-357",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:382-383",
        ],
        "contradicts": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:66 and :487 (logline_acts is the ledger; lab_log deprecated)",
            "00_STRUCTURE.md:138 rule 10 (logline_acts is the single ledger)",
            "06_CLI_FOUNDERS_GUIDE.md:21,282,288-298 (CLI writes exclusively to logline_acts)",
        ],
        "evidence": [
            "line 10: 'The single ledger lives in Supabase project ipfbjwhnhgbxoynqmfxz, table public.lab_log'",
            "line 21: 'Rule: Before any Lab process is activated, consult lab_log'",
            "MCP tool table at lines 348-357 routes every write/read through lab_log",
        ],
        "requested_action": "decide the doc's normative statement (logline_acts) and rewrite the lab_log-normative sections; keep historical note",
    },
    {
        "id": "D3",
        "slug": "active_examples_target_deprecated_process",
        "severity": "high",
        "state": "confirmed",
        "title": "Active process-layer examples build records against deprecated activate.devin_session.v1",
        "drift_class": "doc_references_deprecated_process",
        "docs": [
            "09_processes/lab/examples/devin-session.complete.md:21",
            "09_processes/lab/examples/devin-session.missing-evidence.md:21",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:63,70,127",
            "09_processes/lab/examples/composition-by-hash.md:138,262",
        ],
        "contradicts": [
            "09_processes/lab/PROCESS_CATALOG.md:321-327 ('Do not activate new records against these')",
            "12_TERMINOLOGY_TRANSITION.md:228 (legacy terminology belongs in _archive/ or marked legacy)",
        ],
        "evidence": [
            "research-experiment.route-to-devin.md:63 sets `process: activate.devin_session.v1` inside the envelope named route-to-devin",
            "research-experiment.route-to-devin.md:70 asserts 'For now, devin-session.v1 remains content for backward compatibility'",
            "research-experiment.route-to-devin.md:127 labels devin-session.v1.md as the route-to-devin envelope contract",
            "composition-by-hash.md:262 presents route-to-devin.v1 as a possible future rename, though the contract already exists at processes/route-to-devin.v1.md",
            "neither devin-session example carries a legacy/deprecated marker; both live in the active process layer, not _archive/",
        ],
        "requested_action": "mark the two devin-session examples legacy (or archive them) and repoint the route-to-devin and composition examples at activate.route_to_devin.v1",
    },
    {
        "id": "D4",
        "slug": "terminology_transition_open_decision_and_doc_range",
        "severity": "medium",
        "state": "confirmed",
        "title": "12_TERMINOLOGY_TRANSITION.md still marks route-to-devin as an open decision and scopes root doctrine to docs 00-11",
        "drift_class": "stale_transition_state",
        "docs": [
            "12_TERMINOLOGY_TRANSITION.md:38",
            "12_TERMINOLOGY_TRANSITION.md:14",
            "12_TERMINOLOGY_TRANSITION.md:179",
        ],
        "contradicts": [
            "09_processes/lab/PROCESS_CATALOG.md:275-277 (route-to-devin.v1 is active, devin-session.v1 deprecated)",
            "repo root contains doctrine docs 12 through 17 (13, 14, 15, 16, 17 exist)",
        ],
        "evidence": [
            "line 38 term map: 'Devin Session | route-to-devin (open decision)'",
            "line 14 scopes current root doctrine to 'Root docs (00-11)'",
            "17_LAB_FOUNDERS_GUIDE.md exists and is dated 2026-06-21 but falls outside the declared 00-11 doctrine range",
        ],
        "requested_action": "close the route-to-devin decision in the term map and widen the doctrine range to the docs that exist",
    },
    {
        "id": "D5",
        "slug": "structure_file_count_and_missing_entries",
        "severity": "medium",
        "state": "confirmed",
        "title": "00_STRUCTURE.md file-count claim and tree are stale; junk file present at repo root",
        "drift_class": "claim_without_evidence",
        "docs": [
            "00_STRUCTURE.md:3",
            "00_STRUCTURE.md:10-25",
        ],
        "contradicts": [
            "git ls-files | wc -l == 313",
            "test_hello.txt exists at repo root with content 'hello'",
        ],
        "evidence": [
            "line 3 claims '309 arquivos uteis. Sem .DS_Store. Sem lixo.' while `git ls-files | wc -l` reports 313 tracked files",
            "the Belief Layer block is labelled '(00-08, 11)' but enumerates 12 through 16",
            "17_LAB_FOUNDERS_GUIDE.md, HANDOFF.md and test_hello.txt are tracked but absent from the tree",
        ],
        "requested_action": "regenerate the tree and count from git, or drop the count claim; decide whether test_hello.txt is junk to remove",
    },
    {
        "id": "D6",
        "slug": "clock_implementation_claim_unverifiable",
        "severity": "high",
        "state": "ghost",
        "title": "15_LAB_CLOCK.md and HANDOFF.md claim clock/executor implementation in cli/src/main.rs, which is absent from this repo and has no repo pointer",
        "drift_class": "claim_without_evidence",
        "docs": [
            "15_LAB_CLOCK.md:262-275",
            "15_LAB_CLOCK.md:216-222",
            "HANDOFF.md:382-424",
        ],
        "contradicts": [
            "no .rs file is tracked in this repo (git ls-files finds none)",
            "CORPUS/configs contains only agent-plugin/; the referenced lab-clock.env.template and launchd plists do not exist",
        ],
        "evidence": [
            "15_LAB_CLOCK.md:264 'Implemented in the lab CLI (cli/src/main.rs)' with a list of shipped subcommands",
            "15_LAB_CLOCK.md:216-220 names a different layout (crates/lab-clock/src/{lib,time,ruler}.rs, cli/src/commands/{clock,executor}.rs)",
            "no repository, commit, or hash is cited for either layout, so the claim cannot be verified or refuted from this repo",
        ],
        "requested_action": "cite the implementing repo and commit hash for the shipped subcommands, or restate the section as planned; keep as Ghost until cited",
        "ghost_reason": "implementation may exist outside this repo; unknown is not false",
    },
    {
        "id": "D7",
        "slug": "acp_plan_dangling_doc_number",
        "severity": "low",
        "state": "confirmed",
        "title": "14_LAB_ACP_AGENT_PLAN.md promises 15_LAB_SCHEDULER_OPERATIONS.md, but number 15 is taken by 15_LAB_CLOCK.md and the file does not exist",
        "drift_class": "invented_wiring",
        "docs": [
            "14_LAB_ACP_AGENT_PLAN.md:264",
        ],
        "contradicts": [
            "15_LAB_CLOCK.md occupies doc number 15",
            "no 15_LAB_SCHEDULER_OPERATIONS.md is tracked",
        ],
        "evidence": [
            "14_LAB_ACP_AGENT_PLAN.md:264 lists '15_LAB_SCHEDULER_OPERATIONS.md (runbook)' under 'Files to create'",
            "root listing shows 15_LAB_CLOCK.md at that number; the runbook is 16_LAB_PRODUCTION_RUNBOOK.md",
        ],
        "requested_action": "renumber the promised runbook or point the plan at 16_LAB_PRODUCTION_RUNBOOK.md",
    },
    {
        "id": "D8",
        "slug": "devin_web_inventory_claims_unverified",
        "severity": "medium",
        "state": "ghost",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md states Devin Web inventory counts (17 legacy playbooks, 19 mostly ActGraph-era knowledge notes) with no evidence reference",
        "drift_class": "claim_without_evidence",
        "docs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:8",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:40-42",
        ],
        "contradicts": [
            "knowledge surfaced to this session is Lab-era, not ActGraph-era (9 Lab notes observed)",
        ],
        "evidence": [
            "playbook inventory could not be listed: devin_playbook_manage(list) returned HTTP 403 'Missing required permission org.devins.use'",
            "9 Lab-era knowledge notes were surfaced to this session (Lab No Fake Green, Devin Boundary, Verification & Critique, Formal Foundations, Field Completion Rules, Content vs Envelope, Process Catalog, Activation States, Security & Trust)",
            "the doc cites no snapshot date or export for its counts",
        ],
        "requested_action": "attach a dated inventory export or mark the counts as an observation dated 2026-06-21; keep as Ghost until an export exists",
        "ghost_reason": "counts may have been accurate when written; current inventory is only partially observable from this session",
    },
    {
        "id": "D9",
        "slug": "ledger_unreachable_migration_state_unknown",
        "severity": "high",
        "state": "ghost",
        "title": "Ledger claims cannot be verified: Supabase project ipfbjwhnhgbxoynqmfxz is INACTIVE, so lab_log drop state and logline_acts contents are unknown",
        "drift_class": "unverifiable_infrastructure_claim",
        "docs": [
            "00_STRUCTURE.md:138",
            "migrations/README.md (Current migrations table, status Pending)",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:66",
        ],
        "contradicts": [],
        "evidence": [
            "supabase MCP get_project(ipfbjwhnhgbxoynqmfxz) returns status INACTIVE",
            "supabase MCP execute_sql('select 1') fails: 'Connection terminated due to connection timeout' (3 attempts)",
            "migrations/README.md marks 2026-06-21_drop_legacy_lab_log.sql as Pending; no applied-migration evidence exists in repo",
        ],
        "requested_action": "no action taken: restoring the project is an external effect requiring review; re-run this audit's ledger checks after the owner restores the project",
        "ghost_reason": "database state is not observable while the project is paused; unknown is not false",
    },
]


def jcs(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def content_hash(act):
    return "sha256:" + hashlib.sha256(jcs(act)).hexdigest()


def memory_register_act(f):
    act = {
        "who": WHO,
        "did": "observed",
        "this": "doc-audit finding {run}/{fid}: {title}".format(run=RUN_ID, fid=f["id"], title=f["title"]),
        "when": {"registered_at": NOW},
        "confirmed_by": "none",
        "if_ok": "",
        "if_doubt": "archive_inert",
        "if_not": "",
        "status": "candidate",
        "AUX": {
            "process": "activate.memory_register.v1",
            "activation_state": "pending_completion",
            "activation_blocker": "ledger_unreachable:supabase_project_ipfbjwhnhgbxoynqmfxz_INACTIVE",
            "source": "playbook:lab_doc_drift_audit",
            "run_id": RUN_ID,
            "repo": "Santo-Andre-Laboratory/DOCS",
            "git_commit": GIT_COMMIT,
            "request_kind": "doc-audit",
            "finding_id": f["id"],
            "finding_state": f["state"],
            "severity": f["severity"],
            "drift_class": f["drift_class"],
            "docs_affected": f["docs"],
            "contradicted_by": f["contradicts"],
            "evidence": f["evidence"],
            "requested_action": f["requested_action"],
            "tags": ["doc-audit", "drift", f["drift_class"], f["state"]],
        },
    }
    if f.get("ghost_reason"):
        act["AUX"]["ghost_reason"] = f["ghost_reason"]
    return act


def main():
    os.makedirs(os.path.join(RUN_DIR, "candidate_acts"), exist_ok=True)
    os.makedirs(os.path.join(RUN_DIR, "output"), exist_ok=True)
    os.makedirs(os.path.join(RUN_DIR, "admission"), exist_ok=True)

    registered = []
    for f in FINDINGS:
        act = memory_register_act(f)
        h = content_hash(act)
        name = "observed_doc_drift_{id}_{slug}.candidate.act.json".format(id=f["id"].lower(), slug=f["slug"])
        path = os.path.join(RUN_DIR, "candidate_acts", name)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(act, fh, indent=2, ensure_ascii=False, sort_keys=True)
            fh.write("\n")
        registered.append({"finding_id": f["id"], "state": f["state"], "severity": f["severity"],
                           "title": f["title"], "candidate_act": "candidate_acts/" + name,
                           "content_hash": h, "docs_affected": f["docs"]})
        f["_hash"] = h
        f["_file"] = "candidate_acts/" + name

    findings_json = {
        "run_id": RUN_ID,
        "process": "activate.memory_register.v1",
        "repo": "Santo-Andre-Laboratory/DOCS",
        "git_commit": GIT_COMMIT,
        "observed_at": NOW,
        "hash_method": "sha256 over JCS-canonical JSON (sorted keys, no whitespace, UTF-8)",
        "confirmed": [r for r in registered if r["state"] == "confirmed"],
        "ghosts": [r for r in registered if r["state"] == "ghost"],
    }
    with open(os.path.join(RUN_DIR, "output", "findings.json"), "w", encoding="utf-8") as fh:
        json.dump(findings_json, fh, indent=2, ensure_ascii=False, sort_keys=True)
        fh.write("\n")

    # artifact hashes over written files
    artifacts = {}
    for rel in sorted(["output/findings.json", "logs/commands.log"] + [r["candidate_act"] for r in registered]):
        p = os.path.join(RUN_DIR, rel)
        artifacts[rel] = "sha256:" + hashlib.sha256(open(p, "rb").read()).hexdigest()

    confirmed = [f for f in FINDINGS if f["state"] == "confirmed"]
    ghosts = [f for f in FINDINGS if f["state"] == "ghost"]

    closure = {
        "who": WHO,
        "did": "attach_evidence",
        "this": "runs/2026-08-16/doc-drift-audit/{run}/".format(run=RUN_ID),
        "when": {"observed_at": NOW, "completed_at": NOW},
        "confirmed_by": "hashes",
        "if_ok": "mark_evidence_attached",
        "if_doubt": "create_ghost_record",
        "if_not": "mark_evidence_incomplete",
        "status": "pending_completion",
        "AUX": {
            "process": "activate.evidence_closure.v1",
            "activation_state": "pending_completion",
            "activation_blocker": "evidence_store_unavailable:supabase_project_ipfbjwhnhgbxoynqmfxz_INACTIVE",
            "subject_ref": "doc-drift-audit:{run}:Santo-Andre-Laboratory/DOCS@{commit}".format(run=RUN_ID, commit=GIT_COMMIT),
            "idempotency_key": "doc-drift-audit:{run}:{commit}".format(run=RUN_ID, commit=GIT_COMMIT),
            "evidence_refs": [
                "runs/2026-08-16/doc-drift-audit/{run}/README.md".format(run=RUN_ID),
                "runs/2026-08-16/doc-drift-audit/{run}/output/findings.json".format(run=RUN_ID),
                "runs/2026-08-16/doc-drift-audit/{run}/logs/commands.log".format(run=RUN_ID),
            ],
            "artifact_hashes": artifacts,
            "input_record_hashes": {f["id"]: f["_hash"] for f in FINDINGS},
            "process_id": "activate.evidence_closure.v1",
            "started_at": "2026-08-16T23:00:00Z",
            "completed_at": NOW,
            "result_status": "drift_confirmed",
            "logs_or_trace": "runs/2026-08-16/doc-drift-audit/{run}/logs/commands.log".format(run=RUN_ID),
            "artifact_refs": sorted(artifacts.keys()),
            "confirmed_findings": [f["id"] for f in confirmed],
            "ghost_findings": [f["id"] for f in ghosts],
            "scope": "documentation drift only; no doc content was modified by this audit",
            "non_claims": [
                "no record in this run folder is registered in the ledger",
                "no process was activated",
                "no doc was fixed",
                "ledger state was not observable: supabase project INACTIVE",
            ],
            "hash_method": "sha256 over JCS-canonical JSON (sorted keys, no whitespace, UTF-8)",
        },
    }
    closure_hash = content_hash(closure)
    admission = {
        "admitted_refs": [],
        "rejected_refs": [],
        "pending_refs": [{"finding_id": f["id"], "content_hash": f["_hash"], "candidate_act": f["_file"],
                          "target_process": "activate.memory_register.v1"} for f in FINDINGS]
        + [{"finding_id": "closure", "content_hash": closure_hash,
            "candidate_act": "candidate_acts/attached_doc_drift_audit_evidence.candidate.act.json",
            "target_process": "activate.evidence_closure.v1"}],
        "reason_pending": "ledger and evidence store unreachable: supabase project ipfbjwhnhgbxoynqmfxz is INACTIVE; Devin may not admit Acts",
    }
    with open(os.path.join(RUN_DIR, "admission", "pending_refs.json"), "w", encoding="utf-8") as fh:
        json.dump(admission, fh, indent=2, ensure_ascii=False, sort_keys=True)
        fh.write("\n")
    closure_path = os.path.join(RUN_DIR, "candidate_acts",
                                "attached_doc_drift_audit_evidence.candidate.act.json")
    with open(closure_path, "w", encoding="utf-8") as fh:
        json.dump(closure, fh, indent=2, ensure_ascii=False, sort_keys=True)
        fh.write("\n")

    lines = []
    a = lines.append
    a("# Doc Drift Audit — {run}".format(run=RUN_ID))
    a("")
    a("Run folder is operational evidence. It is not the ledger.")
    a("")
    a("| Field | Value |")
    a("|---|---|")
    a("| Run ID | `{run}` |".format(run=RUN_ID))
    a("| Repo | `Santo-Andre-Laboratory/DOCS` @ `{c}` |".format(c=GIT_COMMIT))
    a("| Observed at | `{n}` |".format(n=NOW))
    a("| Requested by | playbook `!lab_doc_drift_audit` (after `!lab_read_first`) |")
    a("| Executed by | `{w}` |".format(w=WHO))
    a("| Confirmed drifts | {n} |".format(n=len(confirmed)))
    a("| Ghosts (preserved uncertainty) | {n} |".format(n=len(ghosts)))
    a("| Docs modified by this run | 0 |")
    a("| Records registered in ledger | 0 (project INACTIVE) |")
    a("")
    a("## Question, method, stop rule")
    a("")
    a("- **Question:** which active Lab docs no longer match the current process layer, and which claims lack evidence?")
    a("- **Method:** read `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`; then diff active docs against the process layer with repo-wide greps, a relative-link checker, a backticked-path existence checker, and read-only infrastructure probes (supabase project status, Devin playbook listing).")
    a("- **Evidence plan:** every finding cites file:line in this repo at the audited commit, or the exact tool output that failed.")
    a("- **Stop rule:** stop at registration. Findings are registered as candidates; docs are not edited in this run.")
    a("- **Next rule:** owner reviews candidates, decides direction for D2 and D5, then a follow-up run may fix docs one finding at a time.")
    a("- **Environment capture:** `logs/commands.log`; admission state in `admission/pending_refs.json`.")
    a("")
    a("## What this run is not")
    a("")
    a("- No doc was fixed. Findings are registered first, per playbook.")
    a("- No record here is admitted or registered in `public.logline_acts`. Every act in `candidate_acts/` is a candidate at `pending_completion`.")
    a("- No process was activated. `activate.memory_register.v1` and `activate.evidence_closure.v1` are cited as target contracts, not run.")
    a("- Ledger state was not observed: supabase project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE` and SQL times out. Restoring it is an external effect and was not attempted.")
    a("")
    a("## Confirmed drift")
    a("")
    a("| ID | Severity | Finding | Primary evidence | Candidate act |")
    a("|---|---|---|---|---|")
    for f in confirmed:
        a("| {id} | {sev} | {t} | `{d}` | [`{n}`]({n}) |".format(
            id=f["id"], sev=f["severity"], t=f["title"], d=f["docs"][0],
            n=f["_file"]))
    a("")
    a("## Ghosts — preserved uncertainty (unknown is not false)")
    a("")
    a("| ID | Severity | Finding | Why it stays a Ghost | Candidate act |")
    a("|---|---|---|---|---|")
    for f in ghosts:
        a("| {id} | {sev} | {t} | {g} | [`{n}`]({n}) |".format(
            id=f["id"], sev=f["severity"], t=f["title"], g=f.get("ghost_reason", ""), n=f["_file"]))
    a("")
    a("## Findings in detail")
    a("")
    for f in FINDINGS:
        a("### {id} — {t}".format(id=f["id"], t=f["title"]))
        a("")
        a("- **State:** {s} · **Severity:** {sev} · **Drift class:** `{dc}`".format(
            s=f["state"], sev=f["severity"], dc=f["drift_class"]))
        a("- **Docs affected:** " + ", ".join("`{d}`".format(d=d) for d in f["docs"]))
        if f["contradicts"]:
            a("- **Contradicted by:**")
            for c in f["contradicts"]:
                a("  - {c}".format(c=c))
        a("- **Evidence:**")
        for e in f["evidence"]:
            a("  - {e}".format(e=e))
        a("- **Requested action (not taken here):** {r}".format(r=f["requested_action"]))
        a("- **Candidate act:** [`{n}`]({n}) — `{h}`".format(n=f["_file"], h=f["_hash"]))
        a("")
    a("## Evidence closure candidate")
    a("")
    a("[`candidate_acts/attached_doc_drift_audit_evidence.candidate.act.json`](candidate_acts/attached_doc_drift_audit_evidence.candidate.act.json) — `{h}`".format(h=closure_hash))
    a("")
    a("It cites every finding hash, hashes every artifact in this folder, and stays at `pending_completion` because the evidence store (`{p}`) is unavailable.".format(p="supabase:ipfbjwhnhgbxoynqmfxz"))
    a("")
    a("## Hash method")
    a("")
    a("`content_hash = sha256(JCS(act))`, where JCS is RFC 8785-style canonical JSON: keys sorted, no insignificant whitespace, UTF-8. No floats appear in these records. Artifact hashes are `sha256` over file bytes as committed.")
    a("")
    a("## Unknowns and next action")
    a("")
    a("- Ledger contents, `lab_log` drop state, and whether these candidates already exist in memory: unknown while the supabase project is paused.")
    a("- Whether the `lab` CLI clock/executor code exists: unknown from this repo (D6).")
    a("- Devin Web playbook inventory: not readable by this session (HTTP 403 `org.devins.use`) (D8).")
    a("- Next action for the owner: review the candidates, decide D2 and D5 direction, then register with `lab` once the ledger is reachable.")
    a("")
    with open(os.path.join(RUN_DIR, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print("closure_hash", closure_hash)
    for f in FINDINGS:
        print(f["id"], f["_hash"])


GIT_COMMIT = os.popen("git -C {r} rev-parse --short HEAD".format(r=ROOT)).read().strip()

if __name__ == "__main__":
    main()
