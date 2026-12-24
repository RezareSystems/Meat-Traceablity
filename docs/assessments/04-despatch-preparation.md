# AU-ASMT-04 · Preparation of Livestock for Despatch

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)), which follow the schemas in `src/schemas/`. To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Ensures livestock are fit to travel and are assembled and transported with minimal stress and contamination: fitness to travel, curfews, safe yards and ramps, transporter selection and journey length. Checked for each consignment. Based on LPA Element 4. References: LPA Element 4; AWSS 2.4.2-2.4.4.

| Field | Value |
|---|---|
| **Object type** | Facility |
| **Topics** | Animal Welfare (proposed Australian extension; no UNECE topic)<br>[10.05 Sanitary and Phytosanitary Measures](https://vocabulary.uncefact.org/conformity-topics/sanitary-and-phytosanitary-measures)<br>[04.05 Standards Adherence](https://vocabulary.uncefact.org/conformity-topics/standards-adherence) |
| **Status** | Draft |
| **Data** | [04-despatch-preparation.json](04-despatch-preparation.json) |

## Criteria

<a id="au-asmt-04-c1"></a>
### AU-ASMT-04-C1 · Fitness to travel

| Field | Value |
|---|---|
| **Description** | Only animals fit for travel are selected; no sick or injured animals consigned. |
| **Reference** | LPA El.4 checklist 2 |
| **Status** | Draft |

<a id="au-asmt-04-c2"></a>
### AU-ASMT-04-C2 · Curfews and bobby calf requirements

| Field | Value |
|---|---|
| **Description** | Pre-consignment curfews enforced for slaughter stock; bobby calves prepared per the Bobby Calf NVD. |
| **Reference** | LPA El.4 checklist 4, 6 |
| **Threshold values** | Slaughter cattle: curfew of at least 6 hours; sheep and goats: at least 12 hours dry (unless the customer specifies otherwise). Bobby calves: 5 to 30 days old, fed within 6 hours of transport, transported for less than 12 hours |
| **Status** | Draft |

<a id="au-asmt-04-c3"></a>
### AU-ASMT-04-C3 · Yard and ramp safety and compliance

| Field | Value |
|---|---|
| **Description** | Vehicles inspected before loading; ramps and forcing pens comply with AS 5340:2020. |
| **Reference** | LPA El.4 checklist 3; AWSS 2.4.4 |
| **Status** | Draft |

<a id="au-asmt-04-c4"></a>
### AU-ASMT-04-C4 · Transporter selection and transport records

| Field | Value |
|---|---|
| **Description** | Transporters operate under a recognised QA program or meet transport safety standards; transport details recorded (vehicle registration, key times). |
| **Reference** | LPA El.4 checklist 1, 5; AWSS 2.4.3 |
| **Status** | Draft |

<a id="au-asmt-04-c5"></a>
### AU-ASMT-04-C5 · Journey length

| Field | Value |
|---|---|
| **Description** | Journey duration is recorded and within land transport limits for the class of stock. |
| **Reference** | Proposed: limits per Australian Animal Welfare Standards (land transport) - to confirm; not covered by LPA |
| **Status** | Draft |

## Performance metrics

<a id="au-asmt-04-p1"></a>
### AU-ASMT-04-P1 · Fitness to travel conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-04-C1 is met. Allowed values: MET, NOT_MET. Source: LPA El.4 checklist 2. |
| **Status** | Draft |

<a id="au-asmt-04-p2"></a>
### AU-ASMT-04-P2 · Curfews and bobby calf requirements conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-04-C2 is met. Allowed values: MET, NOT_MET. Source: LPA El.4 checklist 4, 6. |
| **Status** | Draft |

<a id="au-asmt-04-p3"></a>
### AU-ASMT-04-P3 · Yard and ramp safety and compliance conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-04-C3 is met. Allowed values: MET, NOT_MET. Source: LPA El.4 checklist 3; AWSS 2.4.4. |
| **Status** | Draft |

<a id="au-asmt-04-p4"></a>
### AU-ASMT-04-P4 · Transporter selection and transport records conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-04-C4 is met. Allowed values: MET, NOT_MET. Source: LPA El.4 checklist 1, 5; AWSS 2.4.3. |
| **Status** | Draft |

<a id="au-asmt-04-p5"></a>
### AU-ASMT-04-P5 · Journey length conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-04-C5 is met. Allowed values: MET, NOT_MET. Source: Proposed: limits per Australian Animal Welfare Standards (land transport) - to confirm; not covered by LPA. |
| **Status** | Draft |

<a id="au-asmt-04-p6"></a>
### AU-ASMT-04-P6 · Journey duration

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `HUR` |
| **Description** | Time from loading to unloading for the consignment. Reports on criterion AU-ASMT-04-C5. |
| **Status** | Draft |

[← All assessments](README.md)
