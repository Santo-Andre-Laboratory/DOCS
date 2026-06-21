# Supply Chain and Release Evidence

Status: release evidence standard.

## Purpose

Every significant release should be explainable from source to artifact.

## Required release evidence

- git tag/commit;
- build command;
- test command;
- conformance command;
- SBOM where applicable;
- provenance attestation where applicable;
- artifact hash;
- signer/attester identity;
- known limitations;
- rollback path;
- release note;
- candidate Act if the release changes institutional consequence.

## External alignments

- SLSA provenance for how an artifact was produced;
- in-toto attestations for supply-chain claims;
- SPDX or CycloneDX for SBOMs;
- Sigstore/cosign where signing is practical.

## Non-claim

A signed artifact proves identity/integrity of an artifact and possibly its build path. It does not prove the software is correct or institutionally authorized.
