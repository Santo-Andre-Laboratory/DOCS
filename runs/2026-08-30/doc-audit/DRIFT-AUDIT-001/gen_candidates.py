#!/usr/bin/env python3
"""Generate doc-audit candidate acts for run DRIFT-AUDIT-001.

Produces flat nine-slot logline.receipt.v0 drafts under candidate_acts/.
Hashes are filled by external/LogLine-Foundation/conformance/tools/verify-receipt.mjs --fill.
"""
import json
import os
import pathlib

RUN = pathlib.Path(__file__).resolve().parent
OUT = RUN / "candidate_acts"
OUT.mkdir(parents=True, exist_ok=True)

WHO = "devin/438dd9395b074b12afe5c10ab46be247"
WHEN = "2026-08-30T23:00:00Z"
REPO_REV = "958b9ec"

FINDINGS = [
    dict(
        id="DRIFT-001",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:13_DEVIN_WEB_LAB_INTEGRATION.md:single-ledger-declared-as-lab_log",
        severity="high",
        drift_class="stale_doc",
        claim="13_DEVIN_WEB_LAB_INTEGRATION.md declares the single ledger to be public.lab_log (lines 10, 16, 21, 62, 348-352).",
        observed="00_STRUCTURE.md rule 10 and the same doc's own line 66 state that lab_log is deprecated and that logline_acts is the single ledger; migrations/2026-06-21_drop_legacy_lab_log.sql drops lab_log.",
        evidence=[
            "13_DEVIN_WEB_LAB_INTEGRATION.md:10",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:16",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:21",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:66",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:348-352",
            "00_STRUCTURE.md:138",
            "migrations/2026-06-21_drop_legacy_lab_log.sql",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-002",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:deprecated-process-listed-runnable",
        severity="high",
        drift_class="stale_doc",
        claim="CURRENT_RUNNABLE_PROCESSES.md lists activate.devin_session.v1 as active under Runnable Now.",
        observed="PROCESS_CATALOG.md marks activate.devin_session.v1 Deprecated (do not activate) and processes/devin-session.v1.md repeats the prohibition; activate.route_to_devin.v1, which supersedes it, is absent from the snapshot entirely. Snapshot generated_at is 2026-06-21T17:00:00Z.",
        evidence=[
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17",
            "09_processes/lab/PROCESS_CATALOG.md:65-71",
            "09_processes/lab/processes/devin-session.v1.md:23-25",
            "09_processes/lab/processes/route-to-devin.v1.md:137",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-003",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:09_processes/lab/examples:pre-transition-process-framing",
        severity="medium",
        drift_class="stale_doc",
        claim="Active-layer examples describe the route-to-devin transition as a future possibility and register against the deprecated process: examples/research-experiment.route-to-devin.md sets AUX process to activate.devin_session.v1 and states devin-session.v1 remains content for backward compatibility; examples/composition-by-hash.md says devin-session.v1 may become route-to-devin.v1 in a future version.",
        observed="route-to-devin.v1 already exists as an Active envelope contract in the same layer; examples/devin-session.complete.md and devin-session.missing-evidence.md remain unmarked as legacy.",
        evidence=[
            "09_processes/lab/examples/research-experiment.route-to-devin.md:63",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:70",
            "09_processes/lab/examples/composition-by-hash.md:262",
            "09_processes/lab/processes/route-to-devin.v1.md:2",
            "09_processes/lab/PROCESS_CATALOG.md:20-22",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-004",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:13_DEVIN_WEB_LAB_INTEGRATION.md:knowledge-base-state-stale",
        severity="medium",
        drift_class="stale_doc",
        claim="Doc states 19 knowledge notes currently exist, mostly ActGraph-era, and proposes a Lab-era rewrite as future work (sections 2.4 and 8).",
        observed="The Devin knowledge base now holds 24 notes and the proposed Lab-era rewrite already exists, including Tier 0 (Lab Structure, Lab Terminology Transition, Lab Vision, Lab Doctrine) and Tier 1 (Lab Process Catalog, Lab Content vs Envelope, Lab Activation States, Lab Field Completion Rules).",
        evidence=[
            "13_DEVIN_WEB_LAB_INTEGRATION.md:43",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:301",
            "logs/knowledge_notes_listing.txt",
        ],
        confirmed="devin_knowledge_listing",
    ),
    dict(
        id="DRIFT-005",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:15_LAB_CLOCK.md:files-section-references-nonexistent-paths",
        severity="high",
        drift_class="invented_wiring",
        claim="15_LAB_CLOCK.md Files section lists crates/lab-clock/src/lib.rs, crates/lab-clock/src/time.rs, crates/lab-clock/src/ruler.rs, cli/src/commands/clock.rs, cli/src/commands/executor.rs, CORPUS/configs/lab-clock.env.template and CORPUS/configs/launchd/com.minilab.lab-{clock,executor}.plist.",
        observed="None of these paths exist. CORPUS/configs contains only agent-plugin/; there is no launchd directory, no crates/ tree and no cli/ tree in the repo. The same document's Current implementation status section says all clock and executor code lives in cli/src/main.rs, contradicting the module layout it lists. No repository, commit or hash is cited for the CLI source.",
        evidence=[
            "15_LAB_CLOCK.md:214-223",
            "15_LAB_CLOCK.md:262-274",
            "logs/path_existence_checks.txt",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-006",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:cli-source-claims-unevidenced-and-contradictory",
        severity="medium",
        drift_class="claim_without_evidence",
        claim="06_CLI_FOUNDERS_GUIDE.md:114 states the CLI is ~/cli/src/main.rs (1684 lines) and proven running on lab-256; 17_LAB_FOUNDERS_GUIDE.md:162 and :882 state the same file is a single Rust binary of ~3200 lines.",
        observed="The two figures contradict each other, neither is dated, and the CLI source is not present in this repo nor cited by repository URL, commit or content hash, so no claim about it can be verified from the doc layer. HANDOFF.md attributes clock, executor, budget and MCP server code to the same single file with no verifiable reference.",
        evidence=[
            "06_CLI_FOUNDERS_GUIDE.md:114",
            "17_LAB_FOUNDERS_GUIDE.md:162",
            "17_LAB_FOUNDERS_GUIDE.md:882",
            "HANDOFF.md:9-45",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-007",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:00_STRUCTURE.md:index-and-file-count-stale",
        severity="medium",
        drift_class="stale_doc",
        claim="00_STRUCTURE.md opens with '309 arquivos uteis. Sem .DS_Store. Sem lixo.' and maps the repo layers through 16_LAB_PRODUCTION_RUNBOOK.md.",
        observed="Revision 958b9ec tracks 313 files in git, not 309. The map omits 17_LAB_FOUNDERS_GUIDE.md, HANDOFF.md, .gitignore, the root .devin/ directory and test_hello.txt; test_hello.txt contains the single word 'hello', which contradicts 'Sem lixo'.",
        evidence=[
            "00_STRUCTURE.md:3",
            "00_STRUCTURE.md:9-24",
            "test_hello.txt",
            "logs/file_inventory.txt",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-008",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:12_TERMINOLOGY_TRANSITION.md:root-doctrine-range-stale",
        severity="low",
        drift_class="stale_doc",
        claim="12_TERMINOLOGY_TRANSITION.md states current root doctrine lives in 'Root docs (00-11)'.",
        observed="Root doctrine now extends to 17: 12 through 17 exist as root docs, and 00_STRUCTURE.md itself maps the belief layer through 16.",
        evidence=[
            "12_TERMINOLOGY_TRANSITION.md:14",
            "00_STRUCTURE.md:9-24",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-009",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:09_processes/lab/PROCESS_CATALOG.md:draft-processes-without-contracts",
        severity="low",
        drift_class="claim_without_evidence",
        claim="PROCESS_CATALOG.md lists Draft processes projection-build.v1 and external-effect-airlock.v1, and the Lab Process Catalog knowledge note repeats them as activate.projection_build.v1 and activate.external_effect_airlock.v1.",
        observed="No contract documents exist for either process in 09_processes/lab/processes/, and the catalog entries carry no process_id prefix, so the knowledge note's activate.* identifiers are not sourced from any contract.",
        evidence=[
            "09_processes/lab/PROCESS_CATALOG.md:55-63",
            "logs/path_existence_checks.txt",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-010",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:CORPUS/.devin/rules:gate-as-current-admission-authority",
        severity="high",
        drift_class="actgraph_term_in_active_doc",
        claim="Always-on rule files assert Gate authority as current law: CORPUS/.devin/rules/canon-boundary.md states 'Devin output is always candidate until it passes the Gate' and 'Only the Gate admits consequence'; CORPUS/.devin/instructions.md and CORPUS/.devin/REVIEW.md repeat it. Root docs 04, 05, 10 and 16 also use the gate as the acting admission authority.",
        observed="12_TERMINOLOGY_TRANSITION.md maps Gate to 'activation boundary / process contract evaluator' and records that the heavy admission door was replaced by permissive registration plus contractual activation. Unlike _archive/ material, these rule files are injected into every Devin session working in this repo, so the ActGraph-era term is operationally active rather than historical.",
        evidence=[
            "CORPUS/.devin/rules/canon-boundary.md:14",
            "CORPUS/.devin/rules/canon-boundary.md:15",
            "CORPUS/.devin/instructions.md:25",
            "CORPUS/.devin/instructions.md:34",
            "CORPUS/.devin/instructions.md:37",
            "CORPUS/.devin/REVIEW.md:10",
            "12_TERMINOLOGY_TRANSITION.md:28",
            "12_TERMINOLOGY_TRANSITION.md:9",
            "16_LAB_PRODUCTION_RUNBOOK.md:177",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-011",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:09_processes/lab:when-slot-shape-conflicts-with-canon",
        severity="medium",
        drift_class="stale_doc",
        claim="Process contracts require a structured when slot (required_modes: registered_at / completed_at / observed_at) and the active examples encode when as a YAML map.",
        observed="canon logline.receipt.v0 and CORPUS/.devin/rules/canon-boundary.md require nine flat string slots with rich structure in AUX; conformance schemas/logline.receipt.v0.schema.json types when as string; CORPUS/contracts/declared_pdf_conformance_correction.candidate.act.json already declared the flat shape mandatory. The process layer and the canon layer therefore disagree on the shape of an admissible record.",
        evidence=[
            "09_processes/lab/processes/memory-register.v1.md:33",
            "09_processes/lab/processes/memory-register.v1.md:50-51",
            "09_processes/lab/examples/memory-register.raw.md:13-14",
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json",
            "CORPUS/.devin/rules/canon-boundary.md:8",
            "CORPUS/.devin/rules/canon-boundary.md:12",
            "CORPUS/contracts/declared_pdf_conformance_correction.candidate.act.json",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="DRIFT-012",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:.devin/config.local.json:credential-committed-to-repository",
        severity="critical",
        drift_class="security",
        claim="CORPUS/.devin/rules/security.md:8 states that secrets never go into docs, prompts, candidate Acts, run reports or screenshots, and CORPUS/.devin ships config.local.json only as an .example.",
        observed="The root file .devin/config.local.json is tracked in git and carries an mcpServers.devin-platform Authorization header holding a live-looking Devin API key (prefix 'Bearer cog_', 63 characters). Value not reproduced here. Requires rotation and untracking; out of scope for doc repair.",
        evidence=[
            ".devin/config.local.json",
            "CORPUS/.devin/rules/security.md:8",
            "CORPUS/.devin/config.local.json.example",
            "logs/git_tracked_devin_config.txt",
        ],
        confirmed="repo_file_evidence",
    ),
    dict(
        id="GHOST-001",
        this="doc-audit:Santo-Andre-Laboratory/DOCS:always-on-lab-claims-unverifiable-ledger-paused",
        severity="high",
        drift_class="ghost",
        claim="15_LAB_CLOCK.md, 16_LAB_PRODUCTION_RUNBOOK.md and 17_LAB_FOUNDERS_GUIDE.md describe a Lab that runs continuously: clock daemon keeping a synchronized ruler, executor consuming the queue, and the ledger as the live source of custody.",
        observed="Supabase project ipfbjwhnhgbxoynqmfxz (santoandre.database, eu-west-1) reports status INACTIVE and SQL execution times out, so neither the operating claims nor the ledger's current contents can be verified from here. No evidence of failure either: the state is unknown, not false. Registration of these findings into public.logline_acts is blocked until the project is restored.",
        evidence=[
            "logs/supabase_project_status.txt",
            "15_LAB_CLOCK.md:254-260",
            "16_LAB_PRODUCTION_RUNBOOK.md",
        ],
        confirmed="none",
    ),
]


def slots(f):
    is_ghost = f["drift_class"] == "ghost"
    return {
        "receipt_version": "logline.receipt.v0",
        "who": WHO,
        "did": "observed_doc_drift" if not is_ghost else "observed_unverifiable_claim",
        "this": f["this"],
        "when": WHEN,
        "confirmed_by": f["confirmed"],
        "if_ok": "",
        "if_doubt": "archive_inert" if not is_ghost else "",
        "if_not": "",
        "status": "pending_completion",
        "json_canonicalization": "jcs-rfc8785",
        "process": "activate.memory_register.v1",
        "process_class": "content",
        "kind": "memory",
        "source": "lab_doc_drift_audit",
        "run_id": "DRIFT-AUDIT-001",
        "finding_id": f["id"],
        "severity": f["severity"],
        "drift_class": f["drift_class"],
        "subject_repo": "Santo-Andre-Laboratory/DOCS",
        "subject_revision": REPO_REV,
        "claim": f["claim"],
        "observed": f["observed"],
        "evidence_refs": f["evidence"],
        "registration_note": "Candidate material, not admitted truth. No documentation was modified by this audit. status stays pending_completion because no ledger write has occurred.",
        "ledger_target": "public.logline_acts@ipfbjwhnhgbxoynqmfxz",
        "ledger_state": "unwritten",
        "pending_reason": "ledger_unreachable:supabase_project_inactive",
        "when_modes": {"registered_at": WHEN, "observed_at": WHEN},
        "tags": ["doc-audit", "drift", f["drift_class"]],
    }


for f in FINDINGS:
    p = OUT / f"{f['id'].lower()}.memory-register.candidate.act.json"
    p.write_text(json.dumps(slots(f), indent=2, ensure_ascii=False) + "\n")
    print("wrote", os.path.relpath(p, RUN))
