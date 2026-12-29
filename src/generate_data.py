import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

FACILITIES = ["Port Said", "Suez", "Ismailia", "South Sinai", "Luxor", "Aswan"]
TESTS = {
    "Potassium": {"unit": "mmol/L", "normal": (3.5, 5.1), "low_crit": 2.6, "high_crit": 6.4, "owner": "Lab QA Team"},
    "Hemoglobin": {"unit": "g/dL", "normal": (12.0, 16.0), "low_crit": 6.2, "high_crit": 19.5, "owner": "Hematology Team"},
    "Glucose": {"unit": "mg/dL", "normal": (70, 140), "low_crit": 42, "high_crit": 480, "owner": "Endocrine QA"},
    "Troponin": {"unit": "ng/mL", "normal": (0.00, 0.03), "low_crit": 0.00, "high_crit": 0.18, "owner": "Cardiology Ops"},
}
DIAGNOSIS_CODES = ["I21.9", "E11.9", "N18.9", "D64.9", "R07.9", "I10"]


def generate_dataset(num_rows: int = 1200, output_path: str = "data/clinical_labs_sample.csv") -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    start_date = datetime(2026, 11, 1)

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "patient_id",
            "encounter_date",
            "facility",
            "test_name",
            "result_value",
            "unit",
            "diagnosis_code",
            "owner",
        ])

        for i in range(1, num_rows + 1):
            patient_id = f"P-{1000 + i}"
            encounter_date = (start_date + timedelta(days=random.randint(0, 58))).strftime("%Y-%m-%d")
            facility = random.choice(FACILITIES)
            test_name = random.choice(list(TESTS.keys()))
            meta = TESTS[test_name]

            # Generate mostly normal values, with ~8% critical anomalies
            roll = random.random()
            if roll < 0.04:
                result_value = round(random.uniform(meta["low_crit"], meta["normal"][0] * 0.75), 2)
            elif roll < 0.08:
                result_value = round(random.uniform(meta["normal"][1] * 1.15, meta["high_crit"]), 2)
            else:
                result_value = round(random.uniform(meta["normal"][0], meta["normal"][1]), 2)

            unit = meta["unit"]
            diagnosis_code = random.choice(DIAGNOSIS_CODES)
            owner = meta["owner"]

            # Inject intentional missing data for governance auditing
            if random.random() < 0.06:
                result_value = ""
            if random.random() < 0.09:
                diagnosis_code = ""
            if random.random() < 0.03:
                unit = ""

            writer.writerow([
                patient_id,
                encounter_date,
                facility,
                test_name,
                result_value,
                unit,
                diagnosis_code,
                owner,
            ])

    print(f"Generated {num_rows} rows -> {output_path}")


if __name__ == "__main__":
    generate_dataset()