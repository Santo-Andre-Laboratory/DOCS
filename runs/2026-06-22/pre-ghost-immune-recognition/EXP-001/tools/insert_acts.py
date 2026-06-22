#!/usr/bin/env python3
"""Generate SQL INSERT statements for the candidate Acts."""
import json
import os

RUN_DIR = os.path.dirname(os.path.dirname(__file__))
CANDIDATE_DIR = os.path.join(RUN_DIR, "candidate_acts")

def load_act(filename):
    path = os.path.join(CANDIDATE_DIR, filename)
    with open(path) as f:
        return json.load(f)

exp_act = load_act("research_experiment.candidate.act.json")
ev_act = load_act("evidence_closure.candidate.act.json")

def gen_insert(act):
    content_hash = act["hashes"]["content_hash"]
    tuple_hash = act["hashes"]["tuple_hash"]
    act_json = json.dumps(act, ensure_ascii=False).replace("'", "''")
    return (
        f"INSERT INTO public.logline_acts (content_hash, tuple_hash, receipt_version, act) "
        f"VALUES ('{content_hash}', '{tuple_hash}', 'logline.receipt.v0', '{act_json}'::jsonb) "
        f"ON CONFLICT (content_hash) DO NOTHING "
        f"RETURNING content_hash, who, did, status;"
    )

print("=== Research Experiment Act ===")
print(gen_insert(exp_act))
print()
print("=== Evidence Closure Act ===")
print(gen_insert(ev_act))
