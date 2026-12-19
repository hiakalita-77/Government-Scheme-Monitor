"""Generate a clearly synthetic sample CSV for local testing."""

from datetime import date, timedelta
import random
import pandas as pd

random.seed(17)
districts = ["Goalpara", "Dhubri", "Bongaigaon", "Barpeta"]
blocks = ["Lakhipur", "Dudhnoi", "Jaleswar", "Balijana"]
schemes = ["Housing Assistance", "Farmer Support", "Education Assistance"]
statuses = ["Pending", "Approved", "Rejected"]

rows = []
for i in range(1, 101):
    applied = date.today() - timedelta(days=random.randint(1, 300))
    rows.append({
        "application_id": f"APP{i:04d}",
        "applicant_name": f"Sample Applicant {i:03d}",
        "age": random.randint(18, 75),
        "district": random.choice(districts),
        "block": random.choice(blocks),
        "scheme_name": random.choice(schemes),
        "application_date": applied.isoformat(),
        "application_status": random.choice(statuses),
        "annual_income": random.choice([60000, 85000, 120000, 180000, 240000]),
        "bank_account_last4": f"{random.randint(0, 9999):04d}",
    })

# Intentionally insert a few data-quality examples for demonstration.
rows[8]["age"] = 150
rows[19]["annual_income"] = -500
rows[29]["application_status"] = "In Review"
rows[39]["application_date"] = (date.today() + timedelta(days=5)).isoformat()
rows[49]["applicant_name"] = ""
rows[59]["bank_account_last4"] = "12A"
rows[69]["application_id"] = rows[68]["application_id"]

pd.DataFrame(rows).to_csv("sample_data/sample_beneficiaries.csv", index=False)
print("Created sample_data/sample_beneficiaries.csv (synthetic data only).")
