"""
Vaccine Cold-Chain & Batch QC Analyzer
Audits vaccine storage temperature logs and basic batch quality-control
metrics, flagging cold-chain excursions and out-of-specification (OOS) batches.
"""

import csv
import os

# Standard reference ranges (customize as needed)
TEMP_MIN_C = 2.0
TEMP_MAX_C = 8.0
PH_MIN = 6.5
PH_MAX = 7.5
MAX_ENDOTOXIN_EU_ML = 0.5


def analyze_vaccine_qc(input_csv: str, output_csv: str = "flagged_batches.csv") -> None:
    if not os.path.exists(input_csv):
        raise FileNotFoundError(f"File not found: {input_csv}")

    total_records = 0
    flagged_rows = []
    temp_excursions = 0
    ph_failures = 0
    sterility_failures = 0
    endotoxin_failures = 0

    with open(input_csv, mode="r", newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        fieldnames = list(reader.fieldnames or []) + ["issues"]

        for row in reader:
            total_records += 1
            issues = []

            # 1. Cold-chain temperature check (2°C to 8°C)
            temp_val = float(row["storage_temp_c"])
            if temp_val < TEMP_MIN_C or temp_val > TEMP_MAX_C:
                issues.append(f"Temp excursion ({temp_val}°C)")
                temp_excursions += 1

            # 2. pH stability check
            ph_val = float(row["ph"])
            if ph_val < PH_MIN or ph_val > PH_MAX:
                issues.append(f"pH out of range ({ph_val})")
                ph_failures += 1

            # 3. Sterility check
            sterility = row["sterility_status"].strip().lower()
            if sterility != "pass":
                issues.append(f"Sterility {row['sterility_status']}")
                sterility_failures += 1

            # 4. Endotoxin check
            endotoxin = float(row["endotoxin_eu_ml"])
            if endotoxin > MAX_ENDOTOXIN_EU_ML:
                issues.append(f"High endotoxin ({endotoxin} EU/mL)")
                endotoxin_failures += 1

            if issues:
                row["issues"] = "; ".join(issues)
                flagged_rows.append(row)

    # Print summary report
    print("=" * 48)
    print("   VACCINE COLD-CHAIN & BATCH QC REPORT")
    print("=" * 48)
    print(f"Total batch records audited : {total_records}")
    print(f"Flagged (OOS) records       : {len(flagged_rows)}")
    print(f"  - Cold-chain excursions   : {temp_excursions}")
    print(f"  - pH out-of-range         : {ph_failures}")
    print(f"  - Sterility failures      : {sterility_failures}")
    print(f"  - Endotoxin failures      : {endotoxin_failures}")
    print("=" * 48)

    # Export flagged records
    if flagged_rows:
        with open(output_csv, mode="w", newline="", encoding="utf-8") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(flagged_rows)
        print(f"Exported {len(flagged_rows)} flagged batch(es) to '{output_csv}'.")
    else:
        print("All batches passed cold-chain and QC checks.")


if __name__ == "__main__":
    analyze_vaccine_qc("sample_vaccine_logs.csv")
