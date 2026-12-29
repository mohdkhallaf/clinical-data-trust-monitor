# Clinical Data Trust & Critical Value Monitor

A lightweight healthcare data governance and auditing tool that evaluates clinical lab data **before** metrics reach executive dashboards—surfacing **critical lab value alerts**, **missing data impact**, **KPI trust scores**, and **clear data ownership**.

> **Live Demo:** [mohdkhallaf.github.io/clinical-data-trust-monitor](https://mohdkhallaf.github.io/clinical-data-trust-monitor/)

![Dashboard Preview](screenshots/dashboard-preview.png)

---

## Why This Project Exists

A polished dashboard packed with 30 KPI cards won't improve clinical decisions if the underlying data is incomplete or hides anomalies. In healthcare, a missed critical value or silently missing diagnosis code can skew KPIs and create real operational risk.

Instead of focusing on flashy visuals, this project answers three foundational governance questions:
1. **Can leadership trust this dataset right now?** *(Dataset Trust Score & Confidence Badge)*
2. **Which patients have critical lab values requiring immediate review?** *(Critical Values Queue)*
3. **Where is data missing, what business process does it break, and who owns the fix?** *(Missing Data & KPI Definitions Registry)*

---

## Latest Audit Snapshot (Synthetic Dataset)

| Metric | Value | Notes |
| :--- | :--- | :--- |
| **Total Records Audited** | `1,200` | Across 6 regional facilities (`Port Said`, `Suez`, `Ismailia`, `South Sinai`, `Luxor`, `Aswan`) |
| **Dataset Trust Score** | **`83.8%`** | **`Medium Confidence`** badge based on row-level completeness |
| **Critical Alerts Flagged** | **`33`** | Flagged against clinical thresholds for Potassium, Hemoglobin, Glucose, and Troponin |
| **Refresh Schedule** | `Daily (06:00 EET)` | Documented directly inside the dashboard |
| **Governance Owner** | `Clinical Data Quality Lead` | Single point of accountability |

---

## Key Features

- **Zero-Dependency Python Audit Engine (`src/audit_engine.py`):** Uses only the Python standard library to validate required fields, calculate missing-data percentages, and apply clinical critical-value thresholds.
- **Synthetic Data Generator (`src/generate_data.py`):** Produces a reproducible 1,200-row clinical lab CSV (`data/clinical_labs_sample.csv`) with intentional critical values and missing fields.
- **Three-Tab Dark-Mode Web Dashboard (`index.html`):**
  - **Executive Trust Summary:** Overall Trust Score, Confidence Badge, and facility-level completeness bars.
  - **Critical Values Queue:** Filterable queue by facility, severity (`CRITICAL HIGH` / `CRITICAL LOW`), and patient/test search.
  - **Missing Data & KPI Definitions:** Shows exact `% missing` per field, business/clinical impact, formulas, refresh schedule, and owners.

---

## Clinical Thresholds & Governance Rules

| Test Name | Critical Low | Critical High | Unit | Data Owner |
| :--- | :--- | :--- | :--- | :--- |
| **Potassium** | `< 2.8` | `> 6.0` | `mmol/L` | Lab QA Team |
| **Hemoglobin** | `< 7.0` | `> 18.5` | `g/dL` | Hematology Team |
| **Glucose** | `< 50.0` | `> 450.0` | `mg/dL` | Endocrine QA |
| **Troponin** | — | `> 0.04` | `ng/mL` | Cardiology Ops |

---

## Repository Structure

```text
clinical-data-trust-monitor/
├── data/
│   ├── clinical_labs_sample.csv   # 1,200 synthetic clinical lab records
│   └── audit_summary.json         # Pre-computed audit results consumed by index.html
├── src/
│   ├── generate_data.py           # Reproducible synthetic dataset generator
│   └── audit_engine.py            # Critical value & missing data audit engine
├── screenshots/
│   └── dashboard-preview.png      # Preview image for README
├── index.html                     # Standalone dark-mode dashboard (GitHub Pages)
└── README.md
