import csv
import json
import os
from collections import defaultdict

CRITICAL_RULES = {
    "Potassium": {"low": 2.8, "high": 6.0, "unit": "mmol/L"},
    "Hemoglobin": {"low": 7.0, "high": 18.5, "unit": "g/dL"},
    "Glucose": {"low": 50.0, "high": 450.0, "unit": "mg/dL"},
    "Troponin": {"low": None, "high": 0.04, "unit": "ng/mL"},
}

REQUIRED_FIELDS = ["result_value", "unit", "diagnosis_code"]


def get_confidence_badge(score: float) -> str:
    if score >= 90:
        return "High Confidence"
    elif score >= 75:
        return "Medium Confidence"
    return "Low Confidence"


def run_audit(
    input_path: str = "data/clinical_labs_sample.csv",
    output_path: str = "data/audit_summary.json",
) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    total_rows = 0
    complete_rows = 0
    missing_counts = defaultdict(int)
    facility_stats = defaultdict(lambda: {"total": 0, "missing_any": 0, "critical": 0})
    critical_alerts = []

    with open(input_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_rows += 1
            facility = row["facility"]
            facility_stats[facility]["total"] += 1

            # 1. Missing Data Check
            row_missing = False
            for field in REQUIRED_FIELDS:
                if not row[field].strip():
                    missing_counts[field] += 1
                    row_missing = True

            if row_missing:
                facility_stats[facility]["missing_any"] += 1
            else:
                complete_rows += 1

            # 2. Critical Value Check
            test_name = row["test_name"]
            raw_val = row["result_value"].strip()
            if raw_val and test_name in CRITICAL_RULES:
                val = float(raw_val)
                rule = CRITICAL_RULES[test_name]
                severity = None

                if rule["low"] is not None and val < rule["low"]:
                    severity = "CRITICAL LOW"
                elif rule["high"] is not None and val > rule["high"]:
                    severity = "CRITICAL HIGH"

                if severity:
                    facility_stats[facility]["critical"] += 1
                    critical_alerts.append({
                        "patient_id": row["patient_id"],
                        "encounter_date": row["encounter_date"],
                        "facility": facility,
                        "test_name": test_name,
                        "result_value": val,
                        "unit": row["unit"] or "MISSING UNIT",
                        "severity": severity,
                        "owner": row["owner"],
                    })

    trust_score = round((complete_rows / total_rows) * 100, 1) if total_rows else 0.0

    summary = {
        "kpi_overview": {
            "total_records": total_rows,
            "complete_records": complete_rows,
            "trust_score_pct": trust_score,
            "confidence_badge": get_confidence_badge(trust_score),
            "total_critical_alerts": len(critical_alerts),
            "data_refresh_schedule": "Daily (06:00 EET)",
            "governance_owner": "Clinical Data Quality Lead",
        },
        "missing_data_audit": {
            field: {
                "missing_count": missing_counts[field],
                "missing_pct": round((missing_counts[field] / total_rows) * 100, 2) if total_rows else 0.0,
                "business_impact": (
                    "Blocks clinical decision"
                    if field == "result_value"
                    else "Breaks DRG/case-mix accuracy"
                    if field == "diagnosis_code"
                    else "Risk of unit-mismatch error"
                ),
            }
            for field in REQUIRED_FIELDS
        },
        "facility_breakdown": {
            fac: {
                "total": stats["total"],
                "critical_alerts": stats["critical"],
                "missing_pct": round((stats["missing_any"] / stats["total"]) * 100, 2) if stats["total"] else 0.0,
            }
            for fac, stats in sorted(facility_stats.items())
        },
        "critical_alerts_queue": sorted(
            critical_alerts, key=lambda x: x["encounter_date"], reverse=True
        )[:100],
    }

    with open(output_path, mode="w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"Audit complete -> {output_path}")
    print(f"Trust Score: {trust_score}% ({summary['kpi_overview']['confidence_badge']})")
    print(f"Critical Alerts Flagged: {len(critical_alerts)}")


if __name__ == "__main__":
    run_audit()