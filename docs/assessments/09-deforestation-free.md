# AU-ASMT-09 · Deforestation-Free Production

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)), which follow the schemas in `src/schemas/`. To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Whether the property's land parcels have been deforested after 31 December 2020, and how forest cover has changed since. Supports EU Deforestation Regulation requirements; also AWSS 1.4.5. References: EUDR; AWSS 1.4.5.

| Field | Value |
|---|---|
| **Object type** | Facility |
| **Topics** | [01.05 Ecosystem Preservation](https://vocabulary.uncefact.org/conformity-topics/ecosystem-preservation)<br>[01.06 Forest Conservation](https://vocabulary.uncefact.org/conformity-topics/forest-conservation) |
| **Status** | Draft |
| **Data** | [09-deforestation-free.json](09-deforestation-free.json) |

## Criteria

<a id="au-asmt-09-c1"></a>
### AU-ASMT-09-C1 · No deforestation after cut-off date

| Field | Value |
|---|---|
| **Description** | No conversion of forest on the PIC's land parcels after 31 December 2020, verified against a certified satellite baseline. |
| **Reference** | EUDR |
| **Threshold values** | Cut-off date: 2020-12-31 |
| **Status** | Draft |

<a id="au-asmt-09-c2"></a>
### AU-ASMT-09-C2 · Clearing only with legal consent

| Field | Value |
|---|---|
| **Description** | Any clearing proceeds only under local, state and national regulations with the required consent. |
| **Reference** | AWSS 1.4.5 |
| **Status** | Draft |

<a id="au-asmt-09-c3"></a>
### AU-ASMT-09-C3 · Definition of deforestation and assessment period

| Field | Value |
|---|---|
| **Description** | The definition of deforestation used and the minimum satellite history assessed (proposed 10 years). |
| **Reference** | AATP example credential |
| **Threshold values** | Minimum assessment period: 10 years (proposed) |
| **Status** | Draft |

## Performance metrics

<a id="au-asmt-09-p1"></a>
### AU-ASMT-09-P1 · No deforestation after cut-off date conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-09-C1 is met. Allowed values: MET, NOT_MET. Source: EUDR. |
| **Status** | Draft |

<a id="au-asmt-09-p2"></a>
### AU-ASMT-09-P2 · Clearing only with legal consent conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-09-C2 is met. Allowed values: MET, NOT_MET. Source: AWSS 1.4.5. |
| **Status** | Draft |

<a id="au-asmt-09-p3"></a>
### AU-ASMT-09-P3 · Definition of deforestation and assessment period conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-09-C3 is met. Allowed values: MET, NOT_MET. Source: AATP example credential. |
| **Status** | Draft |

<a id="au-asmt-09-p4"></a>
### AU-ASMT-09-P4 · Forested land cover

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Description** | Area of the property under forest cover each year. Unit: ha and % of property, by year. Reports on criterion AU-ASMT-09-C1. |
| **Status** | Draft |

<a id="au-asmt-09-p5"></a>
### AU-ASMT-09-P5 · Deforested area since cut-off

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `HAR` |
| **Description** | Area converted from forest since 31 Dec 2020. Reported by year since 2020. Reports on criterion AU-ASMT-09-C1. |
| **Status** | Draft |

<a id="au-asmt-09-p6"></a>
### AU-ASMT-09-P6 · Afforested area since cut-off

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `HAR` |
| **Description** | Area newly forested since 31 Dec 2020. Reported by year since 2020. Reports on criterion AU-ASMT-09-C1. |
| **Status** | Draft |

<a id="au-asmt-09-p7"></a>
### AU-ASMT-09-P7 · Total property area assessed

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `HAR` |
| **Description** | Area of land parcels covered by the assessment. Reports on criterion AU-ASMT-09-C3. Source: AATP example credential. |
| **Status** | Draft |

<a id="au-asmt-09-p8"></a>
### AU-ASMT-09-P8 · Satellite imagery temporal coverage

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `P1` |
| **Description** | Share of the assessment period with usable imagery. Reports on criterion AU-ASMT-09-C3. Source: AATP example credential. |
| **Status** | Draft |

[← All assessments](README.md)
