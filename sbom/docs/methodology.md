# Methodology

## Evidence and interpretation

The selected source artifacts are two CycloneDX 1.7 JSON inventories generated on 10 December 2026 and a Grype JSON report for the production inventory. The public summary script reads their structured fields directly. It counts top-level component entries and scanner match entries, grouping the latter by reported severity. It does not deduplicate advisories, assess exploitability, or validate the CycloneDX schema.

## Reproduction on an authorized npm project

Illustrative commands (not a transcript of the original execution):

```sh
npm ci
npx @cyclonedx/cyclonedx-npm@7.0.1 --output-format JSON --output-file full.cdx.json
npx @cyclonedx/cyclonedx-npm@7.0.1 --omit dev --output-format JSON --output-file production.cdx.json
grype sbom:production.cdx.json -o json > scan.json
python scripts/summarize.py full.cdx.json production.cdx.json scan.json
```

Run only on an authorized project. Check tool options and record the scanner database date; results can change with dependency versions and advisory updates. The public script was executed on the private source reports; the illustrative generation commands were not rerun for this edition.

## CRA context

Regulation (EU) 2024/2847, Annex I Part II (1), addresses component and vulnerability identification and documentation, including an SBOM. Part II (2) and (3) address vulnerability handling and regular security testing and review. Inventory and scanning provide preliminary evidence for these activities, but do not demonstrate conformity. Applicability must be determined separately; products covered by the Medical Device Regulation are excluded from CRA scope. This mapping is preliminary, not a legal determination.
