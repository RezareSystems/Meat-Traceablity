# AU-ASMT-08 · Carbon Accounting - Emissions and Removals

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)), which follow the schemas in `src/schemas/`. To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Whether the producer accounts for the farm's greenhouse gas emissions and removals with a recognised calculator, and the resulting emissions intensity. Based on AWSS 1.6 and the NPF Net GHG Emissions Intensity metric. References: AWSS 1.6.1-1.6.2; NPF Net GHG Emissions Intensity.

| Field | Value |
|---|---|
| **Object type** | Facility |
| **Topics** | [01.01 Greenhouse Gas Emissions](https://vocabulary.uncefact.org/conformity-topics/greenhouse-gas-emissions) |
| **Status** | Draft |
| **Data** | [08-carbon-accounting.json](08-carbon-accounting.json) |

## Criteria

<a id="au-asmt-08-c1"></a>
### AU-ASMT-08-C1 · Current farm GHG account

| Field | Value |
|---|---|
| **Description** | Net emissions estimated with a recognised carbon calculator within the last 12 months. |
| **Reference** | AWSS 1.6.1 |
| **Threshold values** | Account completed within the last 12 months |
| **Status** | Draft |

<a id="au-asmt-08-c2"></a>
### AU-ASMT-08-C2 · Removals accounted for

| Field | Value |
|---|---|
| **Description** | On-farm sequestration (removals) is estimated alongside emissions to give net emissions. |
| **Reference** | NPF Net GHG Emissions Intensity |
| **Status** | Draft |

<a id="au-asmt-08-c3"></a>
### AU-ASMT-08-C3 · Reduction opportunities assessed

| Field | Value |
|---|---|
| **Description** | Opportunities to reduce emissions intensity are assessed for implementation. |
| **Reference** | AWSS 1.6.2 |
| **Status** | Draft |

## Performance metrics

<a id="au-asmt-08-p1"></a>
### AU-ASMT-08-P1 · Current farm GHG account conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-08-C1 is met. Allowed values: MET, NOT_MET. Source: AWSS 1.6.1. |
| **Status** | Draft |

<a id="au-asmt-08-p2"></a>
### AU-ASMT-08-P2 · Removals accounted for conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-08-C2 is met. Allowed values: MET, NOT_MET. Source: NPF Net GHG Emissions Intensity. |
| **Status** | Draft |

<a id="au-asmt-08-p3"></a>
### AU-ASMT-08-P3 · Reduction opportunities assessed conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-08-C3 is met. Allowed values: MET, NOT_MET. Source: AWSS 1.6.2. |
| **Status** | Draft |

<a id="au-asmt-08-p4"></a>
### AU-ASMT-08-P4 · Net GHG emissions intensity

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Description** | Scope 1, 2 and 3 emissions minus on-farm removals, per kg of wool (greasy or clean). Unit: kg CO2e / kg wool (greasy or clean). Reports on criterion AU-ASMT-08-C1. Source: NPF Net GHG Emissions Intensity (hurdle metric). |
| **Status** | Draft |

<a id="au-asmt-08-p5"></a>
### AU-ASMT-08-P5 · Farm-gate liveweight GHG emissions intensity

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Description** | Scope 1 and 2 emissions divided by liveweight gain produced. UNTP performance metric 01.06. Unit: kg CO2e / kg LWG. Reports on criterion AU-ASMT-08-C1. |
| **Status** | Draft |

<a id="au-asmt-08-p6"></a>
### AU-ASMT-08-P6 · Annual removals

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Description** | On-farm sequestration estimated for the year. Unit: t CO2e / year. Reports on criterion AU-ASMT-08-C2. Source: NPF Net GHG Emissions Intensity. |
| **Status** | Draft |

<a id="au-asmt-08-p7"></a>
### AU-ASMT-08-P7 · Carbon calculator used

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | The calculator used for the account. Allowed values: SB-P, SheepBal, G-RES, Other. |
| **Status** | Draft |

[← All assessments](README.md)
