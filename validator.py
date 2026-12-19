"""Validation rules for synthetic scheme application records."""

import pandas as pd

REQUIRED_COLUMNS = [
    "application_id",
    "applicant_name",
    "age",
    "district",
    "block",
    "scheme_name",
    "application_date",
    "application_status",
    "annual_income",
    "bank_account_last4",
]

ALLOWED_STATUSES = {"Pending", "Approved", "Rejected"}
ALLOWED_LAST4 = set("0123456789")


def validate_records(data: pd.DataFrame) -> dict:
    """Return annotated records, issue rows, and rows without detected issues."""
    df = data.copy()
    df["duplicate_id"] = df["application_id"].duplicated(keep=False)

    missing_mask = df[REQUIRED_COLUMNS].isna().any(axis=1)
    # Also treat whitespace-only text values as missing.
    for col in ["application_id", "applicant_name", "district", "block", "scheme_name",
                "application_date", "application_status", "bank_account_last4"]:
        missing_mask = missing_mask | df[col].astype("string").str.strip().eq("").fillna(False)

    age = pd.to_numeric(df["age"], errors="coerce")
    income = pd.to_numeric(df["annual_income"], errors="coerce")
    dates = pd.to_datetime(df["application_date"], errors="coerce")
    status = df["application_status"].astype("string").str.strip()

    invalid_age = age.isna() | ~age.between(0, 120)
    invalid_income = income.isna() | (income < 0)
    invalid_date = dates.isna() | (dates > pd.Timestamp.today().normalize())
    invalid_status = ~status.isin(ALLOWED_STATUSES)
    last4 = df["bank_account_last4"].astype("string").str.strip()
    invalid_last4 = ~last4.str.fullmatch(r"\d{4}", na=False)

    invalid_mask = invalid_age | invalid_income | invalid_date | invalid_status | invalid_last4
    df["missing_required"] = missing_mask
    df["invalid_values"] = invalid_mask
    df["has_issue"] = df["duplicate_id"] | df["missing_required"] | df["invalid_values"]

    issue_records = []
    for idx, row in df.iterrows():
        problems = []
        if bool(row["duplicate_id"]):
            problems.append("Duplicate application ID")
        if bool(row["missing_required"]):
            problems.append("Missing required field")
        if bool(invalid_age.loc[idx]):
            problems.append("Age must be a number from 0 to 120")
        if bool(invalid_income.loc[idx]):
            problems.append("Annual income must be a non-negative number")
        if bool(invalid_date.loc[idx]):
            problems.append("Application date is invalid or in the future")
        if bool(invalid_status.loc[idx]):
            problems.append("Status must be Pending, Approved, or Rejected")
        if bool(invalid_last4.loc[idx]):
            problems.append("Bank account suffix must contain exactly four digits")
        if problems:
            issue_records.append({
                "row_number": int(idx) + 2,
                "application_id": row.get("application_id", ""),
                "issues": "; ".join(problems),
            })

    issues = pd.DataFrame(issue_records, columns=["row_number", "application_id", "issues"])
    cleaned = df.loc[~df["has_issue"]].copy()
    return {"checked": df, "issues": issues, "cleaned": cleaned}
