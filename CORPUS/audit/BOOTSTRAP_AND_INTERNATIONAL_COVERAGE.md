Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Bootstrap and International Pack Coverage

## Finding

The v1 final pack intentionally centered the PDF research method. That was the right decision for the method layer, but it compressed two auxiliary source packs too aggressively:

- the bootstrap pack: startup, first Act, morning war room, canon validator, local cognition farm, institutional map;
- the international registration pack: standards, DOI/citation, RO-Crate/BagIt, software registration, dataset/model registration, provenance, AI governance alignment, templates.

## v2 policy

These packs should not be swallowed into the research method doc. They should be preserved as source archives and referenced as adjacent layers:

```text
PDF Research Method     -> how the Lab does research daily
Bootstrap Pack          -> how the Lab wakes up / starts / checks local organs
International Pack      -> how research material externalizes into citable standards
```

## What v2 added

```text
source_material/original_archives/santo_andre_bootstrap.original.zip
source_material/original_archives/international_registration_pack.original.zip
audit/SOURCE_PRESERVATION.md
```

## What remains separate by design

The bootstrap scripts and international templates are not duplicated in the main research method docs. They remain material source packs. A future implementation pass should install them as separate docs/tools, not merge them into the daily method.

## Rule

Reduce prose, not custody. Compress summaries, not source availability.
