# SBOM and Software Supply Chain Security

**Version 0.1 | Independent product security portfolio | December 2026**

A practical case study of software component inventory and vulnerability discovery for the JavaScript layer of a connected-product companion application. This public edition presents aggregate results derived from real tool outputs while withholding product-specific dependency and vulnerability details.

## Objective and scope

Establish a dependency inventory, distinguish full and production dependency scopes, and use an SBOM as input to vulnerability scanning. This release covers npm dependencies only; it is not an inventory of the shipped application or device firmware.

## Workflow

1. Generate full and production-scope CycloneDX inventories using cyclonedx-npm 7.0.1 (npm 11.21.3).
2. Scan the production-scope SBOM using Grype 0.122.1.
3. Extract aggregate component and vulnerability-match counts.
4. Identify coverage limitations and plan product-specific triage privately.

## Observed results

| Evidence | Result |
|---|---:|
| CycloneDX specification | 1.7 |
| Full inventory component entries | 214 |
| Production inventory component entries | 94 |
| Grype match entries | 51 |
| Critical / High / Medium match entries | 3 / 35 / 13 |

These are counts from the selected December 10 tool outputs, not unique vulnerabilities or confirmed exploitable product weaknesses. A production-scope npm inventory is not proof of runtime inclusion. No remediation or release approval is claimed.

## Repository contents

- [Aggregate evidence](evidence/aggregate-results.json): computed from private tool outputs.
- [Methodology](docs/methodology.md): workflow, interpretation and CRA context.
- [Limitations](docs/limitations.md): coverage, confidentiality and next steps.
- [Summary script](scripts/summarize.py): a small Python utility developed for this public edition and executed against the original reports.

## Next steps

Reconcile dependency references, validate the original BOMs against the applicable schema, assess finding applicability and remediation, and extend inventory coverage to native Android and firmware. Establish repeatable monitoring and release verification.

The original reports and application source are intentionally not included. This is a portfolio case study, not a conformity assessment or a security certification.
