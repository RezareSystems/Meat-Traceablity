# AU-ASMT-09 · Deforestation-Free Production

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)). To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Whether the property's land parcels have been deforested after 31 December 2020, and how forest cover has changed since. Supports EU Deforestation Regulation requirements; also AWSS 1.4.5.

| Field | Value |
|---|---|
| **Type** | ConformanceAssessment |
| **Object type** | Facility |
| **Conformity topics** | [01.05 Ecosystem Preservation](https://vocabulary.uncefact.org/conformity-topics/ecosystem-preservation)<br>[01.06 Forest Conservation](https://vocabulary.uncefact.org/conformity-topics/forest-conservation) |
| **References** | EUDR; AWSS 1.4.5 |
| **Status** | Draft |
| **Data** | [09-deforestation-free.json](09-deforestation-free.json) |

## Criteria

<a id="au-asmt-09-c1"></a>
### AU-ASMT-09-C1 · No deforestation after cut-off date

| Field | Value |
|---|---|
| **Description** | No conversion of forest on the PIC's land parcels after 31 December 2020, verified against a certified satellite baseline. |
| **Conformity topics** | [01.05 Ecosystem Preservation](https://vocabulary.uncefact.org/conformity-topics/ecosystem-preservation)<br>[01.06 Forest Conservation](https://vocabulary.uncefact.org/conformity-topics/forest-conservation) |
| **Reference** | EUDR; was AU-CONF-ENV-01 |
| **Status** | Draft |

<a id="au-asmt-09-c2"></a>
### AU-ASMT-09-C2 · Clearing only with legal consent

| Field | Value |
|---|---|
| **Description** | Any clearing proceeds only under local, state and national regulations with the required consent. |
| **Conformity topics** | [01.05 Ecosystem Preservation](https://vocabulary.uncefact.org/conformity-topics/ecosystem-preservation) |
| **Reference** | AWSS 1.4.5 |
| **Status** | Draft |

<a id="au-asmt-09-c3"></a>
### AU-ASMT-09-C3 · Definition of deforestation and assessment period

| Field | Value |
|---|---|
| **Description** | The definition of deforestation used and the minimum satellite history assessed (proposed 10 years). |
| **Conformity topics** | [01.05 Ecosystem Preservation](https://vocabulary.uncefact.org/conformity-topics/ecosystem-preservation)<br>[01.06 Forest Conservation](https://vocabulary.uncefact.org/conformity-topics/forest-conservation) |
| **Reference** | AATP example credential |
| **Status** | Proposed |

## Assessed performance

<a id="au-asmt-09-p1"></a>
### AU-ASMT-09-P1 · No deforestation after cut-off date conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-09-C1](#au-asmt-09-c1) |
| **Description** | Whether criterion AU-ASMT-09-C1 is met. |
| **Source** | EUDR; was AU-CONF-ENV-01 |
| **Status** | Draft |

<a id="au-asmt-09-p2"></a>
### AU-ASMT-09-P2 · Clearing only with legal consent conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-09-C2](#au-asmt-09-c2) |
| **Description** | Whether criterion AU-ASMT-09-C2 is met. |
| **Source** | AWSS 1.4.5 |
| **Status** | Draft |

<a id="au-asmt-09-p3"></a>
### AU-ASMT-09-P3 · Definition of deforestation and assessment period conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-09-C3](#au-asmt-09-c3) |
| **Description** | Whether criterion AU-ASMT-09-C3 is met. |
| **Source** | AATP example credential |
| **Status** | Proposed |

<a id="au-asmt-09-p4"></a>
### AU-ASMT-09-P4 · Forested land cover

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | ha and % of property, by year |
| **Criterion** | [AU-ASMT-09-C1](#au-asmt-09-c1) |
| **Description** | Area of the property under forest cover each year. |
| **Source** | Proposed in review |
| **Status** | Proposed |

<a id="au-asmt-09-p5"></a>
### AU-ASMT-09-P5 · Deforested area since cut-off

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | ha, by year since 2020 |
| **Criterion** | [AU-ASMT-09-C1](#au-asmt-09-c1) |
| **Description** | Area converted from forest since 31 Dec 2020. |
| **Source** | Proposed in review |
| **Status** | Proposed |

<a id="au-asmt-09-p6"></a>
### AU-ASMT-09-P6 · Afforested area since cut-off

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | ha, by year since 2020 |
| **Criterion** | [AU-ASMT-09-C1](#au-asmt-09-c1) |
| **Description** | Area newly forested since 31 Dec 2020. |
| **Source** | Proposed in review |
| **Status** | Proposed |

<a id="au-asmt-09-p7"></a>
### AU-ASMT-09-P7 · Total property area assessed

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | ha |
| **Criterion** | [AU-ASMT-09-C3](#au-asmt-09-c3) |
| **Description** | Area of land parcels covered by the assessment. |
| **Source** | AATP example credential |
| **Status** | Proposed |

<a id="au-asmt-09-p8"></a>
### AU-ASMT-09-P8 · Satellite imagery temporal coverage

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | % of assessment period |
| **Criterion** | [AU-ASMT-09-C3](#au-asmt-09-c3) |
| **Description** | Share of the assessment period with usable imagery. |
| **Source** | AATP example credential |
| **Status** | Proposed |

[← All assessments](README.md)
