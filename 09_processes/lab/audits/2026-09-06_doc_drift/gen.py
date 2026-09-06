import json, os

D = os.path.dirname(os.path.abspath(__file__))
WHO = "devin:session-43ee7fc9c8ac4d018d38bff2d2f5b294"
NOW = "2026-09-06T23:20:00Z"
SESSION = "https://app.devin.ai/sessions/43ee7fc9c8ac4d018d38bff2d2f5b294"

findings = [
 ("DA-01","high","stale ledger name: active docs name public.lab_log as the single ledger",
  ["13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,348-357,383","03_UNIVERSAL_INBOX_V3.md:7","04_DYNAMIC_PROJECTIONS.md:7","05_ATTENTION_FIELD.md:7","01_UNIVERSAL_INBOX_V1.md:75","02_UNIVERSAL_INBOX_V2.md:79"],"confirmed"),
 ("DA-02","high","deprecated activate.devin_session.v1 listed as runnable; activate.route_to_devin.v1 missing",
  ["09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17","09_processes/lab/PROCESS_CATALOG.md:65-71"],"confirmed"),
 ("DA-03","medium","CURRENT_RUNNABLE_PROCESSES.md claims to be generated; no generator exists in repo",
  ["09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:3-8"],"confirmed"),
 ("DA-04","medium","ActGraph-era 'Gate' used as current mechanism in active docs",
  ["10_FORMAL_FOUNDATIONS_OF_LOGLINE.md:198,468-469,1083","04_DYNAMIC_PROJECTIONS.md:129-170","05_ATTENTION_FIELD.md:152,687","16_LAB_PRODUCTION_RUNBOOK.md:177","10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:4,22,35,41,44"],"confirmed"),
 ("DA-05","medium","00_STRUCTURE.md and 12_TERMINOLOGY_TRANSITION.md:14 do not match repo tree (file count, docs 14-17, HANDOFF.md, .devin/, test_hello.txt)",
  ["00_STRUCTURE.md:3,10,25","12_TERMINOLOGY_TRANSITION.md:14"],"confirmed"),
 ("DA-06","medium","HANDOFF.md and 15_LAB_CLOCK.md claim implementation in cli/src/main.rs; no cli/ in repo",
  ["HANDOFF.md:9-37","15_LAB_CLOCK.md:262-274"],"ghost"),
 ("DA-07","medium","MCP tool wiring in 13 contradicts MCP_TOOLS.md (draft) and HANDOFF.md (implemented set); evidence_store infra undefined",
  ["13_DEVIN_WEB_LAB_INTEGRATION.md:346-357","09_processes/lab/MCP_TOOLS.md","HANDOFF.md:32-36","09_processes/lab/processes/evidence-closure.v1.md:10"],"confirmed"),
 ("DA-08","low","13 claims 19 mostly ActGraph-era knowledge notes; observed 24 notes, 16 Lab-era. '17 legacy playbooks' unverifiable (403)",
  ["13_DEVIN_WEB_LAB_INTEGRATION.md:8,43,301"],"partially_confirmed"),
 ("DA-09","high","committed secret: .devin/config.local.json contains a bearer token; not gitignored",
  [".devin/config.local.json"],"confirmed"),
 ("DA-10","high","single ledger Supabase project ipfbjwhnhgbxoynqmfxz is INACTIVE; lab_log drop migration status unverifiable",
  ["00_STRUCTURE.md:138","migrations/README.md"],"confirmed"),
]

def base(**kw):
    r = {"receipt_version":"logline.receipt.v0"}
    r.update(kw)
    r["json_canonicalization"] = "jcs-rfc8785"
    return r

for fid, sev, text, refs, state in findings:
    r = base(
        who=WHO, did="request_doc_audit", this=f"doc-audit {fid}: {text}", when=NOW,
        confirmed_by="none", if_ok="", if_doubt="archive_inert", if_not="", status="registered",
        process="activate.memory_register.v1", kind="doc-audit", source="lab_doc_drift_audit",
        repo="Santo-Andre-Laboratory/DOCS@958b9ec", finding_id=fid, severity=sev,
        evidence_refs=refs, audit_state=state, session=SESSION,
        ledger_write="not_performed", ledger_write_reason="supabase project ipfbjwhnhgbxoynqmfxz status INACTIVE",
        tags=["doc-audit","drift","meu-lab"],
    )
    json.dump(r, open(os.path.join(D, f"{fid}.memory-register.receipt.json"),"w"), indent=2, ensure_ascii=False)
    if state == "confirmed":
        e = base(
            who=WHO, did="verify_evidence",
            this=f"09_processes/lab/audits/2026-09-06_doc_drift/{fid}.memory-register.receipt.json",
            when=NOW, when_modes={"observed_at": NOW, "completed_at": NOW},
            confirmed_by="hashes", if_ok="mark_evidence_attached", if_doubt="create_ghost_record",
            if_not="mark_evidence_incomplete", status="pending_completion",
            process="activate.evidence_closure.v1",
            subject_ref=f"{fid}.memory-register.receipt.json", evidence_refs=refs,
            artifact_hashes={}, idempotency_key=f"doc-drift-audit:2026-09-06:{fid}",
            process_id="activate.evidence_closure.v1", started_at=NOW, completed_at=NOW,
            result_status="drift_confirmed", logs_or_trace=SESSION,
            artifact_refs=["09_processes/lab/audits/2026-09-06_doc_drift/DOC_DRIFT_AUDIT.md"],
            pending_reason="evidence_store unavailable; ledger INACTIVE; input_record_hash and artifact_hashes filled by fill step",
            ledger_write="not_performed",
        )
        json.dump(e, open(os.path.join(D, f"{fid}.evidence-closure.receipt.json"),"w"), indent=2, ensure_ascii=False)
