# Santo André Research Object Layout

```text
research-object/
  ro-crate-metadata.json
  README.md
  CITATION.cff
  codemeta.json
  datacite-metadata.json
  logline/
    registration.candidate.act.json
    source-acts.redacted.jsonl
    receipts-or-ghosts.redacted.jsonl
  provenance/
    prov-o.ttl
    openlineage-events.jsonl
    mlflow-run-record.json
  software/
    source-snapshot/
    SBOM.spdx.json
    BOM.cyclonedx.json
    slsa-provenance.intoto.jsonl
    sigstore-bundle.json
  data/
    croissant.json
    manifest-sha256.txt
  model/
    model-card.md
  reports/
    report.md
    figures/
  artifacts/
    logs/
    screenshots/
    patches/
```

Minimum metadata: title, version, date, creators, custody owner, access class,
license, relation to LogLine Acts, relation to commit/SWHID if code exists,
relation to dataset/model identifiers if applicable, and non-claims.
