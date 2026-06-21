# Codex / Devin Handoff — Install the Final Research Nation Pack

You are working inside the Santo André Laboratory repo.

Install this package as doc/template/candidate material only.

## Hard constraints

- Do not change pinned canon.
- Do not admit any candidate Act automatically.
- Do not implement a scheduler.
- Do not create a parallel ledger.
- Do not treat the PDF examples as conformant Acts.
- Do not call run folders the ledger.
- Do not publish external packages.

## Install paths

```text
docs/lab/research-nation/
research/
contracts/research-nation/
templates/research-nation/
scorecards/research-nation/
schedules/research-nation/
externalization/research-nation/
```

## First validation

1. Confirm all candidate Acts have nine top-level string slots.
2. Confirm all rich structure lives in AUX top-level fields.
3. Confirm PDF source hash matches `manifest/source_hashes.json`.
4. Confirm no doc claims admitted authority.
5. Produce a PR with docs/templates/candidate material only.

## First live task after review

Prepare `research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json`
for admission by replacing symbolic references with admitted Act hashes.
