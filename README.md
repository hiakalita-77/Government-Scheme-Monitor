# Government Scheme Monitor

An educational Python dashboard for monitoring synthetic scheme applications and identifying data quality issues. This version extends the original Government Scheme Data Monitor with a redesigned analytics interface, searchable records and reporting tools.

## Features

- CSV upload and built-in synthetic sample dataset
- Downloadable sample CSV
- Application metrics and overall data quality score
- Application status, district-wise and data quality charts
- Duplicate ID, missing field and invalid value detection
- Search by application ID or applicant name and filter by status or data quality
- Export validation reports, valid records and summary CSVs

## Technologies

Python, Streamlit, Pandas, Plotly, Git and GitHub.

## Sample data and demo

[Download the synthetic sample CSV](sample_data/sample_beneficiaries.csv). The app loads this sample automatically when no file is uploaded.

Live demo: deployment pending.

<!-- Add your new screenshots and confirmed live URL after testing. -->

## Run locally (Windows)

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project structure

```text
government-scheme-monitor/
  app.py
  validator.py
  generate_sample.py
  requirements.txt
  README.md
  .gitignore
  sample_data/
    sample_beneficiaries.csv
```

## CSV schema

`application_id, applicant_name, age, district, block, scheme_name, application_date, application_status, annual_income, bank_account_last4`

Accepted statuses: Pending, Approved and Rejected. The existing rule-based validator checks duplicate IDs, required fields, age (0–120), non-negative income, valid non-future dates, status and four-digit bank suffixes. Cleaned records contain only rows passing all checks. Issue categories can overlap.

Generate a fresh synthetic sample with `python generate_sample.py`.

## Limitations

This is not an official government service. It does not verify identity, eligibility, payments or authenticity. It has no authentication, database or audit logging. Use synthetic data only; never upload real beneficiary details, Aadhaar numbers or banking information.

## Credits

- Original project and validation logic: [Himangshu Das](https://github.com/himangshu-22/Government-Scheme-Data-Monitor).
- Dashboard adaptation and documentation: [Hia Kalita](https://github.com/hiakalita-77).

Original attribution and Git history are retained. Publication is subject to permission from the original author or an applicable license.
