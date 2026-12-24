# AU-ASMT-08 · Carbon Accounting - Emissions and Removals

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)). To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Whether the producer accounts for the farm's greenhouse gas emissions and removals with a recognised calculator, and the resulting emissions intensity. Based on AWSS 1.6 and the NPF Net GHG Emissions Intensity metric.

| Field | Value |
|---|---|
| **Type** | ConformanceAssessment |
| **Object type** | Facility |
| **Conformity topics** | [01.01 Greenhouse Gas Emissions](https://vocabulary.uncefact.org/conformity-topics/greenhouse-gas-emissions) |
| **References** | AWSS 1.6.1-1.6.2; NPF Net GHG Emissions Intensity |
| **Status** | Draft |
| **Data** | [08-carbon-accounting.json](08-carbon-accounting.json) |

## Criteria

<a id="au-asmt-08-c1"></a>
### AU-ASMT-08-C1 · Current farm GHG account

| Field | Value |
|---|---|
| **Description** | Net emissions estimated with a recognised carbon calculator within the last 12 months. |
| **Conformity topics** | [01.01 Greenhouse Gas Emissions](https://vocabulary.uncefact.org/conformity-topics/greenhouse-gas-emissions) |
| **Reference** | AWSS 1.6.1; was AU-CONF-ENV-02 |
| **Status** | Draft |

<a id="au-asmt-08-c2"></a>
### AU-ASMT-08-C2 · Removals accounted for

| Field | Value |
|---|---|
| **Description** | On-farm sequestration (removals) is estimated alongside emissions to give net emissions. |
| **Conformity topics** | [01.01 Greenhouse Gas Emissions](https://vocabulary.uncefact.org/conformity-topics/greenhouse-gas-emissions) |
| **Reference** | NPF Net GHG Emissions Intensity |
| **Status** | Proposed |

<a id="au-asmt-08-c3"></a>
### AU-ASMT-08-C3 · Reduction opportunities assessed

| Field | Value |
|---|---|
| **Description** | Opportunities to reduce emissions intensity are assessed for implementation. |
| **Conformity topics** | [01.01 Greenhouse Gas Emissions](https://vocabulary.uncefact.org/conformity-topics/greenhouse-gas-emissions) |
| **Reference** | AWSS 1.6.2 |
| **Status** | Draft |

## Assessed performance

<a id="au-asmt-08-p1"></a>
### AU-ASMT-08-P1 · Current farm GHG account conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-08-C1](#au-asmt-08-c1) |
| **Description** | Whether criterion AU-ASMT-08-C1 is met. |
| **Source** | AWSS 1.6.1; was AU-CONF-ENV-02 |
| **Status** | Draft |

<a id="au-asmt-08-p2"></a>
### AU-ASMT-08-P2 · Removals accounted for conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-08-C2](#au-asmt-08-c2) |
| **Description** | Whether criterion AU-ASMT-08-C2 is met. |
| **Source** | NPF Net GHG Emissions Intensity |
| **Status** | Proposed |

<a id="au-asmt-08-p3"></a>
### AU-ASMT-08-P3 · Reduction opportunities assessed conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `MET, NOT_MET` |
| **Criterion** | [AU-ASMT-08-C3](#au-asmt-08-c3) |
| **Description** | Whether criterion AU-ASMT-08-C3 is met. |
| **Source** | AWSS 1.6.2 |
| **Status** | Draft |

<a id="au-asmt-08-p4"></a>
### AU-ASMT-08-P4 · Net GHG emissions intensity

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | kg CO2e / kg wool (greasy or clean) |
| **Criterion** | [AU-ASMT-08-C1](#au-asmt-08-c1) |
| **Description** | Scope 1, 2 and 3 emissions minus on-farm removals, per kg of wool (greasy or clean). |
| **Source** | NPF Net GHG Emissions Intensity (hurdle metric) |
| **Status** | Proposed |

<a id="au-asmt-08-p5"></a>
### AU-ASMT-08-P5 · Farm-gate liveweight GHG emissions intensity

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | kg CO2e / kg LWG |
| **Criterion** | [AU-ASMT-08-C1](#au-asmt-08-c1) |
| **Description** | Scope 1 and 2 emissions divided by liveweight gain produced. UNTP performance metric 01.06. |
| **Source** | Was AU-MET-ENV-01 |
| **Status** | Draft |

<a id="au-asmt-08-p6"></a>
### AU-ASMT-08-P6 · Annual removals

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | t CO2e / year |
| **Criterion** | [AU-ASMT-08-C2](#au-asmt-08-c2) |
| **Description** | On-farm sequestration estimated for the year. |
| **Source** | NPF Net GHG Emissions Intensity |
| **Status** | Proposed |

<a id="au-asmt-08-p7"></a>
### AU-ASMT-08-P7 · Carbon calculator used

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Allowed values** | `SB-P, SheepBal, G-RES, Other` |
| **Criterion** | [AU-ASMT-08-C1](#au-asmt-08-c1) |
| **Description** | The calculator used for the account. |
| **Source** | Proposed in review |
| **Status** | Proposed |

[← All assessments](README.md)
