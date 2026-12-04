# CRA Requirements Mapping for a Connected Wearable Prototype

**Version:** 0.1 · Public case study · 4 December 2026
**Risk input:** [Wearable TARA workbook](https://github.com/SamanehR/wearable-tara-portfolio/blob/main/Wearable_TARA_Public_Case_Study.xlsx)

## Product scope and applicability

This case study examines the first version of an anonymised wearable research kit. The wearable records physiological signals and sends them over Bluetooth to an Android companion app. The app receives, displays and stores recordings locally, along with metadata. The wearable temporarily buffers recordings when the phone is unavailable. The buffer overflow policy, deletion after successful transfer and app metadata retention require verification. The assessed version operates without a cloud service.

For this case study, Annex I is used as an engineering reference. Formal applicability remains open pending assessment of the intended purpose and regulatory status of the wearable and app. CRA Article 2(2)(a) excludes products covered by the Medical Device Regulation (EU) 2017/745. Record the applicability decision and supporting rationale before selecting a conformity assessment route or assessing legal readiness.

## Product security requirements · Annex I, Part I

The TARA describes proposed controls and evidence to collect. **Proposed** means a design measure is identified and verification is pending. **Open** means the public TARA provides insufficient evidence for the full requirement or an applicability decision remains. Scenario IDs point to the source workbook. A linked scenario supports the analysis of a requirement, and the evidence column describes what would substantiate implementation.

| CRA reference | Requirement topic | TARA scenarios | Proposed measure or open issue | Evidence to collect | Status |
| --- | --- | --- | --- | --- | --- |
| I(1) | Risk-based security | All 16 scenarios | Review the product boundary, treatments and remaining risks for a named build. | Reviewed risk assessment, verification results and residual risk decisions | Open |
| I(2)(a) | Known exploitable vulnerabilities at market release | — | Review the released app and firmware components, assess exploitability and resolve release blockers. | Dated component scan, triage decisions and release approval | Open |
| I(2)(b) | Secure defaults and reset | TS-15 | Review default pairing and trust settings. Define and verify reset behaviour. | Default configuration and reset test record | Open |
| I(2)(c) | Security updates and applicable automatic-update behaviour | TS-07, TS-08, TS-17 | Define supported app and firmware update channels and assess automatic updates, notification, opt-out and postponement where applicable. | Update design, applicability rationale and update/recovery tests | Open |
| I(2)(d) | Access controls and reporting possible unauthorised access | TS-01, TS-02, TS-03, TS-04, TS-05, TS-06, TS-11, TS-12, TS-13, TS-15; TS-16 (credential reset and recovery); TS-17 (conditional on unauthorised app access) | Restrict recording and metadata operations, pairing changes and credential recovery to authorised actors. Confirm whether a substitute app can access recordings and enforce authorisation at the relevant interface. The initial app has no product command functionality. Define how suspected unauthorised access is reported. | Permissions and pairing review, authorised and unauthorised recovery checks, app access-control checks where applicable, and reporting evidence | Proposed |
| I(2)(e) | Data confidentiality | TS-01, TS-04, TS-11, TS-14 | Protect device storage, minimise exposure of metadata, review the transfer channel, protect keys and restrict phone storage, export and backup. | Data-flow and storage design, key handling review and access checks | Proposed |
| I(2)(f) | Integrity and reporting corruption | TS-02, TS-05, TS-07, TS-12, TS-15, TS-17 | Protect recordings, identity associations and trust settings against unauthorised changes. Verify software authenticity and define corruption reporting. | Integrity, signing and provenance checks plus detection and reporting evidence | Proposed |
| I(2)(g) | Data minimisation | TS-04 (metadata); TS-01, TS-02, TS-03 (wearable retention); TS-11, TS-12, TS-13 (local recording storage on the phone) | For recording, transfer, display, storage and export, justify the data fields and detail needed for the intended purpose. Use TS-05 and TS-06 to identify the minimum session metadata needed for correct interpretation. Verify the offline buffer and its overflow policy. Confirm when transferred data is removed from the wearable. Identify the app metadata fields and justify the retention periods for recordings and metadata. | Field inventory and purpose rationale, data-flow diagram, storage and retention decisions for the wearable and app | Open · Confirm minimum data and retention on both devices |
| I(2)(h) | Availability and recovery | TS-03, TS-06, TS-08, TS-13, TS-16, TS-18 | Define essential functions and verify the offline buffer and its overflow policy, transfer after reconnection, pairing recovery and app stability. | Storage-full, recovery, update interruption and resilience test results | Proposed |
| I(2)(i) | Impact on availability of connected services | — | Review whether repeated connections, transfers or retries can affect connected devices. Determine applicability against the architecture. | Interface limits, retry policy and documented review or test | Open |
| I(2)(j) | Attack surface | TS-01, TS-07, TS-15, TS-16; TS-17 (conditional on unnecessary installation or update entry points) | Limit exposed debug, programming, pairing and app interfaces. Review where credential reset and recovery are reachable, and expose only operations needed for authorised recovery. For TS-17, identify and remove unnecessary installation or update entry points where present. | Interface inventory, recovery interface review, release configuration and installation or update route review where applicable | Proposed |
| I(2)(k) | Limiting incident impact | TS-03, TS-08, TS-18; TS-13 (proposed backup and recovery) | Assess containment of storage exhaustion, update failures and app faults. For TS-13, if phone-held recordings are deleted and the wearable copy is unavailable, the proposed protected backup would limit permanent data loss by allowing the recordings to be restored. | Mitigation rationale, controlled fault and recovery results, and a restore test with the wearable copy unavailable | Open |
| I(2)(l) | Security event recording and monitoring | TS-02, TS-05; TS-06, TS-12, TS-18 (candidate events) | Build on the proposed auditability of recording and metadata changes. Assess whether to record detected metadata deletion or unexpected loss (TS-06), failed recording integrity or provenance checks (TS-12), and security-relevant input validation failures or receiving-session crashes (TS-18). Define monitoring, user visibility, retention, privacy safeguards and user opt-out. Exclude raw physiological data from event records. | Event design, controlled checks with synthetic data, sample event records and opt-out verification | Open |
| I(2)(m) | Secure permanent removal and secure transfer | — | Define an authorised deletion and reset flow for recordings, settings and pairing material. Review export security. | Device and app deletion tests, backup behaviour and secure-export checks | Open |

## Example · Limiting data loss after deletion (TS-13)

The phone stores recordings that may be needed after the wearable copy becomes unavailable. The TARA proposes restricting deletion to authorised operations under I(2)(d). A protected backup could also limit permanent data loss under I(2)(k). The verification step is to restore a deleted test recording from backup while the wearable copy is unavailable. The restore result is pending.

## Vulnerability handling · Annex I, Part II

| CRA reference | Requirement topic | Plan for the wearable and companion app | Evidence to collect |
| --- | --- | --- | --- |
| II(1) | Components, vulnerabilities and SBOM | Generate a machine-readable SBOM for each selected release build. Track component findings against those releases. | Validated app and firmware SBOMs and dated triage records |
| II(2) | Remediation and security updates | Assign ownership, record affected builds and assess fixes by risk. Plan separate security releases where technically feasible. | Remediation tickets, release notes and fix verification |
| II(3) | Regular security testing | Schedule TARA-driven checks when releases or security-relevant changes occur and define a recurring review cadence. | Test schedule, traceable results and follow-up tickets |
| II(4) | Disclosure of fixed vulnerabilities | Define advisory content, affected versions, impact, severity and user action. Record the justification for any delay where warranted. | Advisory template and publication record |
| II(5) | Coordinated vulnerability disclosure | Define how reports are received, acknowledged, triaged and coordinated. | Approved disclosure policy and workflow |
| II(6) | Reporting contact and third-party coordination | Define a reporting contact and escalation path for findings in shipped dependencies. | Contact verification and supplier escalation record |
| II(7) | Secure update distribution | Confirm firmware and app distribution channels and verification of release authenticity. Assess automatic distribution where applicable. | Release-process records, signing verification and update tests |
| II(8) | Timely distribution and user advisories | Plan prompt delivery of available security fixes, free of charge subject to the stated tailor-made exception, with clear instructions for users. | Distribution records and user advisory |
 
**Current status:** Evidence for the eight process requirements is open in this public assessment.

## SBOM work plan · Annex I, Part II(1)

SBOM generation is the next stage of this case study. Both inventories are pending build inputs.

| Target | Build inputs needed | Planned output | Status |
| --- | --- | --- | --- |
| Android companion app | Actual Gradle project, selected app build variant, release version or commit and resolved runtime dependencies. Review bundled local libraries and native binaries as well. | CycloneDX JSON tied to the selected app build | Pending build inputs |
| Wearable firmware | Actual firmware build, target hardware, release version or commit, vendor SDK and module manifests, and records of components incorporated into the firmware. Include separately shipped firmware or bootloader components where applicable. | Machine-readable SBOM tied to the firmware build | Pending build inputs |

For the app, generate the inventory from the resolved Gradle graph for the selected build and reconcile it with the packaged app. For firmware, use the actual build system and reconcile the inventory with shipped components. Capture each component's name, resolved version or revision, stable identifier where available, and dependency relationships. Check schema validity and coverage before filing the results. Annex I requires at least the top-level dependencies. Include transitive dependencies where the build can establish them. Real component names and versions remain pending release and build evidence.

## Actions before a release assessment

1. **Confirm scope and intended use.** Record the release configuration, included software and regulatory applicability decision.
2. **Generate the Android SBOM.** Start with the actual Gradle project and an identified app build. Obtain firmware build inputs for the next inventory.
3. **Verify the first two controls.** Use synthetic recordings to check storage access for TS-01. Verify firmware authenticity checks for TS-07 on an authorised prototype and record results.
4. **Review the remaining risks and processes.** Document evidence and residual risk decisions, define the support period and user information, and set up reporting for actively exploited vulnerabilities and severe security incidents if Article 14 applies.
5. **Assemble release documentation if CRA applies.** Use Article 31 and Annex VII for technical documentation, Annex II for user information and Article 32 for the applicable conformity route. Record the final applicability and evidence decisions against the released version.

## Sources

- [Regulation (EU) 2024/2847 · Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng)
- [Annex I · Essential cybersecurity requirements](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R2847#page=68)
- [CycloneDX Gradle plugin](https://github.com/CycloneDX/cyclonedx-gradle-plugin)
