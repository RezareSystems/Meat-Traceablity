"""Rules for the public edition of the vocabulary pages.

The source workbook contains internal working notes. The public edition:
  * drops the "Additional Notes" column everywhere;
  * folds the notes that are definitions (verification level, evidence, source documents, firm rules)
    into the element's description, reworded where needed (NOTES_MERGE below);
  * omits discussion-type notes (open questions, "assess whether", "likely", "we believe", etc.);
  * refuses to build if any blocked term or an email address appears (BANNED, plus a local names list).

To review what was kept, read NOTES_MERGE: any element not listed here had its note omitted.
"""

from pathlib import Path


# Sheet title -> (description column to append to, {element ID: text appended to the description})
NOTES_MERGE = {
    "Prioritised Indicators": ("Description", {
        "AU-IND-ENV-01": "Assessed through a digital process; conformance is issued by a digital assessor.",
        "AU-IND-SAFE-01": "Verified at PIC level by an auditor cross-checking treatment records against the NVD. Buffer days remaining is a per-consignment (passport) value, not a credential.",
        "AU-IND-WEL-01": "Verified at PIC level by inspection of records and interview of personnel.",
        "AU-IND-DIET-01": "Verified at PIC level by inspection of records, or through a specific assurance programme. Programmes that bundle pasture-fed with HGP-free and/or antibiotic-free requirements (e.g. 'Never Ever' style programmes) should reference this diet credential together with the separate HGP (AU-IND-SAFE-07) and antimicrobial (AU-IND-SAFE-02) claims, rather than one combined credential.",
        "AU-IND-BIO-01": "Evidence: LPA On-farm Biosecurity Management Plan. Assured via LPA.",
        "AU-IND-WEL-02": "Assessed per consignment, aligned with the NVD; not a per-PIC claim.",
        "AU-IND-SAFE-02": "Aligned with LPA safe and responsible animal treatments; assured via LPA. Independent of feeding regime: pasture-fed status does not imply no antibiotics. Stewardship (restricting prophylactic and HPCIA use) is not the same as an 'antibiotic-free' claim, which would need its own definition and animal-level treatment records (ANIMAL-24).",
        "AU-IND-TRAC-01": "Conformance assessed at PIC level during audit (e.g. LPA).",
        "AU-IND-ENV-03": "Measured upstream (e.g. digital assessment) and confirmed as part of nature conformance.",
        "AU-IND-ENV-04": "Measured upstream (e.g. digital assessment) and confirmed as part of nature conformance.",
        "AU-IND-FIBR-01": "The NWD and eBale act as passport declarations of separate characteristics.",
        "AU-IND-SAFE-03": "Required on the NVD.",
        "AU-IND-SAFE-05": "Required on the NVD.",
        "AU-IND-SAFE-07": "Required on the NVD.",
        "AU-IND-WEL-03": "Required on the NVD.",
        "AU-IND-TRAC-02": "Audited by LPA.",
        "AU-IND-WEL-04": "Assessed at PIC level as part of LPA.",
    }),
    "Conformance Vocabulary & Gaps": ("Credential Description", {
        "AU-CONF-ENV-02": "The calculation method and supporting data are reference criteria within the conformance rule, not part of the transferred data.",
        "AU-CONF-DIET-01": "Requires a defined protocol or rule for use by the credential issuer. Pasture-fed does not automatically mean no HGP or no antibiotics; programmes requiring those combine this credential with AU-CONF-SAFE-08 (HGP-free) and an antimicrobial claim.",
        "AU-CONF-SAFE-02": "Separate from AU-CONF-DIET-01. This credential restricts prophylactic and HPCIA use; it is not an 'antibiotic-free' claim, which would need its own definition and animal-level treatment records (ANIMAL-24).",
        "AU-CONF-SAFE-03": "Supported by NVD or consignment declarations and feed records.",
        "AU-CONF-SAFE-08": "Cattle only. Defined separately from AU-CONF-DIET-01 because pasture-fed status does not imply HGP-free.",
        "AU-CONF-BIO-02": "Property-level conformance, demonstrated through controls under LPA.",
        "AU-CONF-TRAC-01": "Covered by the NLIS Lifetime Traceable flag.",
        "AU-CONF-TRAC-02": "Property-level conformance, demonstrated through controls under LPA.",
    }),
    "Metric Vocabulary & Gaps": ("Metric Description", {
        "AU-MET-ENV-01": "Requires a defined farm boundary and product unit (liveweight off farm), aligned to the voluntary emissions estimation and reporting standard (VEERG).",
    }),
    "Consignment Char Vocab": ("Description & Business Rules", {
        "CONSIGNMENT-21": "Source: eNVD waybill / transporter record.",
        "CONSIGNMENT-22": "Source: eNVD transporter / supply-chain participant.",
        "CONSIGNMENT-23": "Source: eNVD waybill declaration.",
        "CONSIGNMENT-25": "Source: eNVD declaration / movement record.",
        "CONSIGNMENT-27": "Source: eNVD audit metadata.",
        "CONSIGNMENT-28": "Source: eNVD audit metadata.",
        "CONSIGNMENT-29": "Source: eNVD submission metadata.",
        "CONSIGNMENT-30": "Source: eNVD / on-farm treatment record / APVMA WHP evidence.",
        "CONSIGNMENT-31": "Source: eNVD / APVMA ESI data / treatment evidence.",
        "CONSIGNMENT-32": "Source: eNVD / treatment register / APVMA evidence.",
        "CONSIGNMENT-33": "Source: paddock spray records / CVD / NVD.",
        "CONSIGNMENT-34": "Source: treatment records / NVD.",
        "CONSIGNMENT-35": "Source: HGP records / NVD / state rules.",
        "CONSIGNMENT-53": "Source: cattle NVD HGP question / animal-level HGP records.",
        "CONSIGNMENT-36": "Source: NVD question.",
        "CONSIGNMENT-37": "Source: waybill / dispatch and receipt events / transporter log.",
        "CONSIGNMENT-38": "Source: eNVD / dispatch records.",
        "CONSIGNMENT-39": "Source: Bobby Calf NVD / feed and transport records.",
        "CONSIGNMENT-40": "Source: processor receipt records / receipt feedback.",
        "CONSIGNMENT-41": "Source: eNVD waybill / transporter note / receiver record.",
        "CONSIGNMENT-42": "Source: dispatch records.",
        "CONSIGNMENT-43": "Source: Bobby Calf NVD / feed and transport records.",
        "CONSIGNMENT-44": "Source: eNVD welfare declaration / NWD Pain Relief (PR) status.",
        "CONSIGNMENT-45": "Source: National Wool Declaration (NWD) / AWSS eBale record.",
        "CONSIGNMENT-46": "Source: producer animal husbandry register / NWD declaration.",
        "CONSIGNMENT-47": "Source: NFAS feedlot records / feeding declaration.",
        "CONSIGNMENT-48": "Source: Alternate Feedstuff Declaration / auditor verification.",
        "CONSIGNMENT-49": "Source: eNVD Question 1 / PCAS declaration.",
        "CONSIGNMENT-50": "Source: NFAS Feedlot Commodity Statement.",
        "CONSIGNMENT-51": "Source: eNVD v3 API. Do not infer status solely from print timestamps.",
        "CONSIGNMENT-52": "Corresponds to the NVD signature.",
    }),
}

DROP_COLUMNS = {"Additional Notes"}

# Mark revised (purple) workbook cells in the pages. Off: pages show content only; see CHANGELOG.md for changes.
SHOW_REVISION_MARKERS = False

# Applied to every generated file, in order.
REDACTIONS = [
    (" All Task 2 changes are in purple text.", ""),
    ("Revisions: Task 1 bullet", "Revisions: attribute subject bullet"),
]

# Build fails if any of these appear in a generated file (case-insensitive).
BANNED = ["We believe", "Check breadth", "Discuss whether", "Assess whether", "Assess if", "Task 1", "Task 2", "Task 3", "Task 4", "Task 5", "purple"]

# Personal names to block are kept OUT of the repository: list them one per line in
# scripts/banned_terms.local.txt (git-ignored). Email addresses are always blocked.
_local = Path(__file__).with_name("banned_terms.local.txt")
if _local.exists():
    BANNED += [t.strip() for t in _local.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]

TASK_TITLES = {
    "Task 1": "Attribute subject & UNTP columns (2026-12-09)",
    "Task 2": "Pasture-fed vs HGP / antibiotics (2026-12-09)",
    "Task 3": "Whiteboard model alignment (2026-12-10)",
    "Task 4": "Attribute subject restored (2026-12-15)",
    "Task 5": "Assessments added (2026-12-22)",
}
