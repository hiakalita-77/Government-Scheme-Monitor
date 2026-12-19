# Government Scheme Data Quality & Monitoring System

A Python + Streamlit prototype that checks a CSV of scheme application records for common data-quality problems and displays a dashboard.

**Important:** The included records are synthetic examples, not real beneficiary data. This is an educational prototype, not an official government system. It does not verify identity, eligibility, or payment status.

## Features

- Upload a CSV file or use the included synthetic sample.
- Check duplicate application IDs.
- Detect missing required fields.
- Validate age, annual income, application date, status, and a four-digit account suffix.
- Display application-status and data-quality charts.
- Download a validation report, cleaned records, and summary CSV.

## Tech stack

- Python
- Pandas
- Streamlit
- Plotly

## Application Screenshots

### Main Dashboard
![Main Dashboard](<img width="1915" height="1075" alt="Screenshot 2026-12-19 134330" src="https://github.com/user-attachments/assets/9865cb35-e255-4372-8534-d816af6e2c20" />
)

### Data Quality Analysis
![Data Quality Analysis](<img width="1915" height="1075" alt="Screenshot 2026-12-19 134330" src="https://github.com/user-attachments/assets/e355eb68-aac4-4d4a-8e60-c92d2a1196d2" />
)

### Validation Report
![Validation Report](<img width="1917" height="1078" alt="Screenshot 2026-12-19 134420" src="https://github.com/user-attachments/assets/cf8da662-48fe-4342-84ef-e2b625537f1c" />
)

## Run on Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Run on macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV columns

The uploaded CSV must contain these columns:

`application_id, applicant_name, age, district, block, scheme_name, application_date, application_status, annual_income, bank_account_last4`

Accepted application statuses: `Pending`, `Approved`, `Rejected`.

The bank-account field is only a synthetic four-digit suffix in the demo. Never upload full bank account numbers, Aadhaar numbers, or other sensitive personal information.

## Generate a fresh sample

```bash
python generate_sample.py
```

## Project structure

```text
government-scheme-data-monitor/
├── app.py
├── validator.py
├── generate_sample.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_data/
    └── sample_beneficiaries.csv
```

## Validation logic

The validation layer uses deterministic rules. A record is flagged if it has a duplicate application ID, missing required field, invalid age, negative/non-numeric income, invalid/future date, unsupported status, or a bank suffix that is not exactly four digits.

The "cleaned records" download contains only rows that pass these checks. Passing these checks does **not** mean an applicant is eligible or that the record is authentic.

## Limitations and future work

- The current rules are illustrative and should be reviewed with domain experts before real use.
- It uses CSV files and does not have authentication, role-based access, audit logging, or a database.
- It does not determine scheme eligibility.
- Future improvements could include configurable validation rules, PostgreSQL integration, audit trails, user roles, and automated tests.

## Author

Himangshu Das 
Github profile: himangshu-22

