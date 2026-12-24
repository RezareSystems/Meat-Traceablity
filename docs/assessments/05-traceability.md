# AU-ASMT-05 · Provenance, Traceability and Movement Record Keeping

> Draft for technical working group review. These pages are generated from the JSON files beside them (`docs/assessments/*.json`, listed in [`docs/index/assessments.json`](../index/assessments.json)), which follow the schemas in `src/schemas/`. To suggest a change, comment on the pull request or open an issue quoting the ID (e.g. `AU-ASMT-01-C2`).

Ensures livestock movements on and off the property are recorded so animals can be traced: vendor declarations, NLIS identification and database transfers, checks of incoming stock declarations, and lifetime traceability of each animal. Based on LPA Element 5 (Livestock transactions and movements). References: LPA Element 5; AWSS 5.2.1-5.2.4.

| Field | Value |
|---|---|
| **Object type** | Facility |
| **Topics** | [05.06 Origin Tracking](https://vocabulary.uncefact.org/conformity-topics/origin-tracking)<br>[04.06 Supply Chain Traceability](https://vocabulary.uncefact.org/conformity-topics/supply-chain-traceability)<br>[10.05 Sanitary and Phytosanitary Measures](https://vocabulary.uncefact.org/conformity-topics/sanitary-and-phytosanitary-measures) |
| **Status** | Draft |
| **Data** | [05-traceability.json](05-traceability.json) |

## Criteria

<a id="au-asmt-05-c1"></a>
### AU-ASMT-05-C1 · Vendor declarations

| Field | Value |
|---|---|
| **Description** | An LPA NVD accompanies every movement off the property, is completed accurately and kept on file. |
| **Reference** | LPA El.5 checklist 1-2; AWSS 5.2.4 |
| **Status** | Draft |

<a id="au-asmt-05-c2"></a>
### AU-ASMT-05-C2 · NLIS identification

| Field | Value |
|---|---|
| **Description** | Animals are identified with NLIS-approved devices; systems identify individual animals and mobs. |
| **Reference** | LPA El.5 checklist 3, 8; AWSS 5.2.2 |
| **Status** | Draft |

<a id="au-asmt-05-c3"></a>
### AU-ASMT-05-C3 · NLIS movement recording

| Field | Value |
|---|---|
| **Description** | The NLIS database is updated for all movements onto the PIC. |
| **Reference** | LPA El.5 checklist 7; AWSS 5.2.3 |
| **Threshold values** | Within 2 days of arrival |
| **Status** | Draft |

<a id="au-asmt-05-c4"></a>
### AU-ASMT-05-C4 · Incoming stock declaration checks

| Field | Value |
|---|---|
| **Description** | Records of introduced livestock (vendor, address, PIC, NVD) kept and checked; animals bought within WHP/ESI recorded; declarations reconcile with on-farm records. |
| **Reference** | LPA El.5 checklist 4-6 |
| **Status** | Draft |

<a id="au-asmt-05-c5"></a>
### AU-ASMT-05-C5 · Lifetime traceability

| Field | Value |
|---|---|
| **Description** | Each animal has a complete, reconciled lifetime NLIS movement record. |
| **Reference** | — |
| **Status** | Draft |

## Performance metrics

<a id="au-asmt-05-p1"></a>
### AU-ASMT-05-P1 · Vendor declarations conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-05-C1 is met. Allowed values: MET, NOT_MET. Source: LPA El.5 checklist 1-2; AWSS 5.2.4. |
| **Status** | Draft |

<a id="au-asmt-05-p2"></a>
### AU-ASMT-05-P2 · NLIS identification conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-05-C2 is met. Allowed values: MET, NOT_MET. Source: LPA El.5 checklist 3, 8; AWSS 5.2.2. |
| **Status** | Draft |

<a id="au-asmt-05-p3"></a>
### AU-ASMT-05-P3 · NLIS movement recording conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-05-C3 is met. Allowed values: MET, NOT_MET. Source: LPA El.5 checklist 7; AWSS 5.2.3. |
| **Status** | Draft |

<a id="au-asmt-05-p4"></a>
### AU-ASMT-05-P4 · Incoming stock declaration checks conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-05-C4 is met. Allowed values: MET, NOT_MET. Source: LPA El.5 checklist 4-6. |
| **Status** | Draft |

<a id="au-asmt-05-p5"></a>
### AU-ASMT-05-P5 · Lifetime traceability conformance

| Field | Value |
|---|---|
| **Result type** | Determination |
| **Description** | Whether criterion AU-ASMT-05-C5 is met. Allowed values: MET, NOT_MET. |
| **Status** | Draft |

<a id="au-asmt-05-p6"></a>
### AU-ASMT-05-P6 · Days to NLIS movement record

| Field | Value |
|---|---|
| **Result type** | Measure |
| **Unit** | `DAY` |
| **Description** | Days between livestock arrival and the NLIS database update. Reports on criterion AU-ASMT-05-C3. |
| **Status** | Draft |

[← All assessments](README.md)
