"""Government Scheme Data Quality & Monitoring System (prototype)."""

import io
import pandas as pd
import plotly.express as px
import streamlit as st

from validator import validate_records, REQUIRED_COLUMNS

st.set_page_config(page_title="Scheme Data Monitor", page_icon="📊", layout="wide")
st.title("📊 Government Scheme Data Quality & Monitoring")
st.caption("Prototype for validating and summarising scheme application records.")
st.info(
    "This demonstration uses synthetic sample records. Do not upload real beneficiary "
    "personal data unless you have authorisation and appropriate safeguards."
)

with st.sidebar:
    st.header("Upload data")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    st.markdown("**Expected columns**")
    st.code(", ".join(REQUIRED_COLUMNS), language="text")
    st.caption("Use the sample CSV in sample_data/ to test the application.")

if uploaded is not None:
    try:
        raw_df = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read this CSV file: {exc}")
        st.stop()
else:
    st.write("No file uploaded. Showing the included synthetic sample dataset.")
    raw_df = pd.read_csv("sample_data/sample_beneficiaries.csv")

missing_columns = [col for col in REQUIRED_COLUMNS if col not in raw_df.columns]
if missing_columns:
    st.error("The CSV is missing required columns: " + ", ".join(missing_columns))
    st.stop()

result = validate_records(raw_df)
checked = result["checked"]
issues = result["issues"]
cleaned = result["cleaned"]

total = len(raw_df)
issue_rows = int(checked["has_issue"].sum())
valid_rows = total - issue_rows
duplicate_rows = int(checked["duplicate_id"].sum())
missing_cells = int(checked["missing_required"].sum())
invalid_rows = int(checked["invalid_values"].sum())

st.subheader("Overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total records", f"{total:,}")
c2.metric("Valid records", f"{valid_rows:,}")
c3.metric("Records with issues", f"{issue_rows:,}")
c4.metric("Duplicate application IDs", f"{duplicate_rows:,}")

left, right = st.columns(2)
with left:
    st.subheader("Application status")
    status_counts = raw_df["application_status"].fillna("Missing").value_counts().rename_axis("Status").reset_index(name="Records")
    st.plotly_chart(px.pie(status_counts, names="Status", values="Records", hole=0.45), use_container_width=True)
with right:
    st.subheader("Data quality summary")
    quality = pd.DataFrame({
        "Issue type": ["Duplicate application ID", "Missing required fields", "Invalid values"],
        "Records": [duplicate_rows, missing_cells, invalid_rows],
    })
    st.plotly_chart(px.bar(quality, x="Issue type", y="Records", text="Records"), use_container_width=True)

st.subheader("Validation results")
st.write(f"Found **{len(issues):,} issue entries** across **{issue_rows:,} records**.")
if issues.empty:
    st.success("No validation issues were found.")
else:
    st.dataframe(issues, use_container_width=True, hide_index=True)

st.subheader("Application records")
st.dataframe(checked, use_container_width=True, hide_index=True)

st.subheader("Downloads")
d1, d2, d3 = st.columns(3)
d1.download_button(
    "Download validation report",
    data=issues.to_csv(index=False).encode("utf-8"),
    file_name="validation_report.csv",
    mime="text/csv",
)
d2.download_button(
    "Download cleaned records",
    data=cleaned.to_csv(index=False).encode("utf-8"),
    file_name="cleaned_records.csv",
    mime="text/csv",
)
summary = pd.DataFrame([
    {"Metric": "Total records", "Value": total},
    {"Metric": "Valid records", "Value": valid_rows},
    {"Metric": "Records with issues", "Value": issue_rows},
    {"Metric": "Duplicate application IDs", "Value": duplicate_rows},
    {"Metric": "Records with missing required fields", "Value": missing_cells},
    {"Metric": "Records with invalid values", "Value": invalid_rows},
])
d3.download_button(
    "Download summary",
    data=summary.to_csv(index=False).encode("utf-8"),
    file_name="data_quality_summary.csv",
    mime="text/csv",
)

st.caption(
    "Validation is rule-based and intended as a demonstration. It does not verify "
    "eligibility, identity, or the authenticity of government records."
)
