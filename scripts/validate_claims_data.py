import pandas as pd

file_path = "../data/claims_data.xlsx"
df = pd.read_excel(file_path)

issues = []

for index, row in df.iterrows():
    row_number = index + 2

    if pd.isna(row["claim_id"]):
        issues.append(f"Row {row_number}: Missing claim_id")

    if pd.isna(row["patient_id"]):
        issues.append(f"Row {row_number}: Missing patient_id")

    if pd.isna(row["service_date"]):
        issues.append(f"Row {row_number}: Missing service_date")

    try:
        charge = float(row["charge_amount"])
        if charge <= 0:
            issues.append(f"Row {row_number}: Invalid charge_amount (must be positive)")
    except:
        issues.append(f"Row {row_number}: charge_amount is not numeric")

    if pd.isna(row["claim_status"]):
        issues.append(f"Row {row_number}: Missing claim_status")

report_path = "../reports/claims_quality_report.txt"

with open(report_path, "w") as report:
    if issues:
        report.write("CLAIMS DATA QUALITY ISSUES:\n\n")
        for issue in issues:
            report.write(issue + "\n")
    else:
        report.write("No data quality issues found.")

print("Claims data validation complete. Report generated.")
