# Limitations and publication boundary

- The public release deliberately excludes raw SBOMs, dependency names and versions, advisory identifiers, internal paths, product identifiers, source code and architecture details. Aggregate counts still reveal limited information about the project; obtain owner approval before publishing.
- The selected inventories contain 214 and 94 top-level component entries. Earlier baselines may differ; counts are not interchangeable across tool runs.
- Dependency graph completeness is not established. A preliminary reference check found references not represented among top-level components or the root; these require reconciliation. Schema validation is not claimed.
- The 51 scanner matches are not 51 confirmed unique or exploitable product vulnerabilities. Reachability, aliases, deployment context and remediation require private review.
- Native Android, APK and firmware coverage are outside this public release. No continuous monitoring, PSIRT implementation, remediation verification or conformity claim is made.
- The aggregate report is reproducible with the supplied script and original private inputs, but independent reproduction of the exact results is not possible from this repository alone.
