# Data and Corpus Governance

Status: data/corpus management policy.

## Purpose

Control how conversations, docs, code, screenshots, logs, datasets, model outputs and run artifacts become research corpus.

## Corpus classes

| Class | Examples | Default handling |
|---|---|---|
| public source | public docs, open repos | ingest with URL and timestamp |
| internal material | chats, PDFs, screenshots, logs | ingest only into official custody |
| sensitive material | secrets, private customer data, personal data | redact or block before embedding |
| generated material | model outputs, reports, summaries | store as material, not truth |
| admitted semantic material | Acts, receipts, ghosts | read via ledger/projections |

## Data management plan fields

Every corpus collection must declare:

- purpose;
- owner;
- source class;
- custody path;
- digest/hash;
- retention policy;
- redaction policy;
- embedding allowed: yes/no;
- model training allowed: yes/no;
- publication allowed: yes/no;
- relation to research profile/milestone.

## Poisoning controls

- never train or embed untrusted material without source class;
- keep source pointer and extraction timestamp;
- store raw and normalized extraction separately;
- do not let generated summaries replace raw evidence;
- maintain negative examples and known-bad corpora;
- audit high-impact corpus with critic agent.

## FAIR alignment without overclaim

The Lab should make material findable, accessible, interoperable and reusable where practical, but must not claim FAIR compliance unless the dataset has metadata, license, provenance, access policy, and reuse documentation.
