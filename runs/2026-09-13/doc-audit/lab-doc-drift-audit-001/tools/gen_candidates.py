#!/usr/bin/env python3
"""Generate memory-register (doc-audit) and evidence-closure candidate receipts.

Hashes are filled afterwards with the LogLine conformance reference verifier:
  node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs --fill <file>
"""
import json
import pathlib

RUN = pathlib.Path(__file__).resolve().parent.parent
OUT = RUN / "candidate_acts"
OUT.mkdir(exist_ok=True)

WHO = "devin:session-6b9a75f1dd6b4ddbab0ff03dd10fe089"
REGISTERED_AT = "2026-09-13T23:10:00Z"
REPO = "github.com/Santo-Andre-Laboratory/DOCS"
COMMIT = "958b9ec"

FINDINGS = [
    {
        "slug": "runnable-snapshot-lists-deprecated-devin-session",
        "drift_type": "removed_process_referenced",
        "severity": "high",
        "files": ["09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17"],
        "claim": "`activate.devin_session.v1` listed under 'Runnable Now' with status active.",
        "observed": "PROCESS_CATALOG.md:65-71 marks `activate.devin_session.v1` Deprecated ('Do not activate new records against these'). `activate.route_to_devin.v1` (Active) is absent from the snapshot. Snapshot dated 2026-06-21T17:00:00Z; claims to be generated but no generator exists in repo.",
    },
    {
        "slug": "examples-still-route-through-devin-session-v1",
        "drift_type": "removed_process_referenced",
        "severity": "high",
        "files": [
            "09_processes/lab/examples/research-experiment.route-to-devin.md:63",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:70",
            "09_processes/lab/examples/composition-by-hash.md:262",
        ],
        "claim": "Envelope example uses `process: activate.devin_session.v1` and says devin-session 'remains content'; composition example says route-to-devin 'may become' a process in a future version.",
        "observed": "processes/route-to-devin.v1.md exists, is Active, class envelope, and explicitly deprecates devin_session.v1 (line 137). The gold examples contradict the current contract.",
    },
    {
        "slug": "structure-file-count-and-inventory-stale",
        "drift_type": "claim_without_evidence",
        "severity": "medium",
        "files": ["00_STRUCTURE.md:3", "00_STRUCTURE.md:10-25", "12_TERMINOLOGY_TRANSITION.md:14"],
        "claim": "'309 arquivos úteis. Sem lixo.' Belief Layer declared as (00-08, 11); root docs listed through 16; terminology doc says root docs are `00-11`.",
        "observed": "find -type f (excluding .git) = 313. `test_hello.txt` (content: 'hello') and `HANDOFF.md` are untracked by the map. `17_LAB_FOUNDERS_GUIDE.md` exists but is not listed. Root docs run to 17.",
    },
    {
        "slug": "devin-web-doc-knowledge-base-state-stale",
        "drift_type": "stale_state",
        "severity": "medium",
        "files": ["13_DEVIN_WEB_LAB_INTEGRATION.md:43", "13_DEVIN_WEB_LAB_INTEGRATION.md:301"],
        "claim": "'19 notes currently exist, mostly ActGraph-era. Needs to be rewritten for Lab-era doctrine.'",
        "observed": "list_knowledge_notes on 2026-09-13 returned 24 notes; 16 are Lab-era notes matching the Tier 0/1/2 rewrite table in section 8. Planned state is presented as current state.",
    },
    {
        "slug": "inbox-docs-name-lab-log-as-ledger",
        "drift_type": "stale_terminology",
        "severity": "medium",
        "files": [
            "01_UNIVERSAL_INBOX_V1.md:75,87,91,107-110,177,223",
            "02_UNIVERSAL_INBOX_V2.md:79,109",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:350-351",
        ],
        "claim": "Supabase `lab_log` is the fleet's append-only spine / ledger; MCP tools read `lab_log` rows.",
        "observed": "00_STRUCTURE.md rule 10 and migrations/2026-06-21_drop_legacy_lab_log.sql declare `lab_log` legacy and dropped; single ledger is `public.logline_acts`. Docs are not marked legacy and are in the active Belief Layer.",
    },
    {
        "slug": "cli-implementation-paths-not-in-repo",
        "drift_type": "invented_wiring",
        "severity": "medium",
        "files": [
            "06_CLI_FOUNDERS_GUIDE.md:114",
            "15_LAB_CLOCK.md:216-223",
            "15_LAB_CLOCK.md:264",
            "HANDOFF.md:9-45",
        ],
        "claim": "`~/cli/src/main.rs` (1684 lines) 'proven running on lab-256'; Files section lists `crates/lab-clock/src/*.rs`, `cli/src/commands/{clock,executor}.rs`, `CORPUS/configs/lab-clock.env.template`, `CORPUS/configs/launchd/*.plist`; implementation status says `cli/src/main.rs`.",
        "observed": "No `cli/`, `crates/`, `CORPUS/configs/launchd/`, or `lab-clock.env.template` exists in this repo (CORPUS/configs contains only `agent-plugin`). 15_LAB_CLOCK internally inconsistent (crates/commands vs single main.rs). No evidence in repo for 'proven running'. Code may live in another repo: no evidence either way.",
    },
    {
        "slug": "meu-lab-repo-name-not-resolvable",
        "drift_type": "invented_wiring",
        "severity": "medium",
        "files": ["13_DEVIN_WEB_LAB_INTEGRATION.md:251-253", "14_LAB_ACP_AGENT_PLAN.md:185,197"],
        "claim": "GitHub automations/bridges trigger on `Santo-Andre-Laboratory/Meu-Lab`.",
        "observed": "git_list_repos (filter 'meu') returned no repository. The doctrine repo is published as `Santo-Andre-Laboratory/DOCS`. Wiring targets a repo name that does not resolve.",
    },
    {
        "slug": "gate-terminology-in-active-research-fronts",
        "drift_type": "actgraph_term",
        "severity": "low",
        "files": [
            "10_research/fronts/*/profile.md:29 (10 files)",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:4,22,35,41,44",
            "10_research/fronts/human-ai-relay-as-actstream/declared_card_lens.candidate.act.json:18,27,31",
            "16_LAB_PRODUCTION_RUNBOOK.md:177",
            "04_DYNAMIC_PROJECTIONS.md:129-172",
            "05_ATTENTION_FIELD.md:152,687",
            "CORPUS/.devin/rules/canon-boundary.md",
        ],
        "claim": "'does not admit findings without Dan/Gate'; 'the gate is the only thing that turns a held card into a played one'; lab-8gb 'runs the canonical clock and admission gate'; 'Devin output is always candidate until it passes the Gate'.",
        "observed": "12_TERMINOLOGY_TRANSITION.md maps Gate -> activation boundary / process contract evaluator and restricts ActGraph terms to historical docs. These files are active (not in _archive/) and not marked legacy.",
    },
    {
        "slug": "single-ledger-project-inactive",
        "drift_type": "claim_without_evidence",
        "severity": "high",
        "files": ["00_STRUCTURE.md:138", "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:15-19"],
        "claim": "Single ledger `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`; memory_register / evidence_closure 'Runnable Now'.",
        "observed": "Supabase MCP get_project on 2026-09-13T23:05Z returned status INACTIVE; list_tables timed out. Ledger not reachable; nothing can be registered. Runnable snapshot's infra claims are not currently true.",
    },
]


def memory_register(f, idx):
    return {
        "receipt_version": "logline.receipt.v0",
        "who": WHO,
        "did": "observed_doc_drift",
        "this": f"doc-audit: {f['claim']}",
        "when": REGISTERED_AT,
        "confirmed_by": "none",
        "if_ok": "",
        "if_doubt": "archive_inert",
        "if_not": "",
        "status": "registered",
        "process": "activate.memory_register.v1",
        "kind": "doc-audit",
        "when_modes": {"registered_at": REGISTERED_AT},
        "source": {
            "repo": REPO,
            "commit": COMMIT,
            "session": "https://app.devin.ai/sessions/6b9a75f1dd6b4ddbab0ff03dd10fe089",
            "playbook": "Lab Doc Drift Audit",
        },
        "finding": {
            "id": f"DRIFT-{idx:03d}",
            "drift_type": f["drift_type"],
            "severity": f["severity"],
            "files": f["files"],
            "observed": f["observed"],
        },
        "tags": ["doc-audit", "drift", f["drift_type"]],
        "notes": "Candidate record. NOT registered in public.logline_acts: Supabase project ipfbjwhnhgbxoynqmfxz was INACTIVE at audit time. Register via `lab` CLI when the ledger is back.",
        "json_canonicalization": "jcs-rfc8785",
    }


if __name__ == "__main__":
    index = []
    for i, f in enumerate(FINDINGS, 1):
        rec = memory_register(f, i)
        path = OUT / f"memory-register.doc-audit.{i:03d}.{f['slug']}.act.json"
        path.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
        index.append({"id": f"DRIFT-{i:03d}", "file": path.name, "severity": f["severity"], "drift_type": f["drift_type"]})
    (RUN / "output" ).mkdir(exist_ok=True)
    (RUN / "output" / "findings_index.json").write_text(json.dumps(index, indent=2) + "\n")
    print(f"wrote {len(index)} memory-register candidates")
