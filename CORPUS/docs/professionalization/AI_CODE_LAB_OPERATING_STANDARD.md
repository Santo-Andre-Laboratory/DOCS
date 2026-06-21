# AI Code Lab Operating Standard

Status: professional operating standard, candidate material.

## Purpose

Define how Santo Andre Laboratory operates as an AI code laboratory: fast, parallel, evidence-backed, reproducible, and safe enough to compound.

## Core operating chain

```text
Research question
  -> experiment card
  -> intention freeze
  -> sandbox/run folder
  -> execution trace
  -> verification
  -> critique
  -> daily brief
  -> Dan decision
  -> Lab admission candidate
```

## Professional minimum for every experiment

Every experiment must have:

1. question;
2. hypothesis;
3. method;
4. evidence plan;
5. stop/next rule;
6. input corpus pointer or synthetic fixture pointer;
7. run folder;
8. environment capture;
9. scorecard;
10. verifier output;
11. critic output;
12. claim ladder position;
13. decision path.

## Professional minimum for every code change

Every code change must have:

1. source issue/request;
2. branch or patch identifier;
3. tests run;
4. build/check result;
5. rollback note;
6. security note if touching auth, secrets, network or execution;
7. documentation update or explicit no-doc reason;
8. candidate Act if the change modifies institutional consequence.

## Professional minimum for every AI-generated patch

Every AI-generated patch must have:

1. agent/session identifier;
2. input prompt or task card;
3. model/tool used where known;
4. files changed;
5. commands run;
6. failed attempts preserved in summary;
7. verification result;
8. known uncertainty;
9. human review path.

## No fake maturity

The Lab may use professional standards as references, but it must not claim certification or external compliance unless an actual audit path exists.

## Output classes

| Output | Internal status | External status |
|---|---|---|
| Run folder | evidence substrate | not publication |
| MLflow/W&B run | material tracking | not authority |
| DVC/lakeFS object | data custody | not truth |
| OpenTelemetry trace | operational telemetry | not truth |
| SLSA/in-toto attestation | build provenance | not semantic proof |
| RO-Crate/DOI | external research object | not internal law |
| Admitted Act | semantic consequence | internal truth |
