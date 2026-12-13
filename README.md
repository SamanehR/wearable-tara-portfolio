# Connected Wearable Product Security Portfolio

An anonymised extract from a security assessment of a real wearable prototype and its Android companion app. The assessment covers physiological recordings, transfer from the device to the app, and visualisation in the app.

[Download the Excel workbook](./Wearable_TARA_Public_Case_Study.xlsx)

[Read the CRA requirements mapping](./Wearable_CRA_Public_Case_Study.md)

The CRA case study links the wearable’s risks to Annex I requirements, proposed controls and the evidence needed to verify them.

## Software supply chain security (SBOM)

[Read the SBOM and vulnerability assessment case study (v0.1)](./sbom/README.md)

The case study covers CycloneDX npm inventories, Grype vulnerability scanning and Python-based aggregate evidence extraction. Raw dependency and vulnerability reports are withheld for confidentiality. Native Android and firmware coverage, finding triage and remediation verification remain future work.

## What the TARA workbook shows

The workbook traces 16 scenarios from the assets and affected security properties through possible consequences, risk ratings, and proposed controls. The scenarios cover recordings and metadata on the wearable, device firmware, pairing credentials, and recordings and software on the companion app.

| Sheet | Contents |
| --- | --- |
| TARA | Assets, threat and damage scenarios, impact and feasibility ratings, risk values, CAL, proposed treatment, and evidence to collect |
| Scope | Assessment boundaries and interpretation of the results |
| Annex G Reference | Attack-potential factors and feasibility thresholds used in the assessment |
| H.8 Risk Matrix | Risk lookup by impact and attack feasibility |
| E.1 CAL Matrix | CAL lookup by impact and attack vector |

Impact, feasibility, risk and CAL are calculated in Excel. The ratings are preliminary engineering estimates. The controls and checks are proposed, with verification and residual risk assessment pending.
