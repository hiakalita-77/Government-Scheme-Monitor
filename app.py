"""Educational scheme monitoring dashboard, adapted from Himangshu Das's prototype."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from validator import validate_records, REQUIRED_COLUMNS

SAMPLE = Path(__file__).resolve().parent / 'sample_data' / 'sample_beneficiaries.csv'
st.set_page_config(page_title='Scheme Monitor | Analytics', page_icon='📊', layout='wide')
st.markdown('''<style>
[data-testid="stSidebar"] {background:#10243d;}
[data-testid="stSidebar"] :is(h1,h2,h3,p,label) {color:#e2e8f0;}
[data-testid="stMetric"] {background:#f1f5f9;border:1px solid #dbe4ee;border-top:4px solid #0d9488;border-radius:12px;padding:16px;}
[data-testid="stMetric"] :is(p,div) {color:#10243d;}
.hero {background:linear-gradient(110deg,#10243d,#115e59);padding:28px;border-radius:14px;color:white;margin-bottom:20px;}
.hero h1 {color:white;margin:0;font-size:2rem;}
.hero p {color:#dbeafe;margin:8px 0 0;}
</style><div class="hero"><h1>Government Scheme Monitor</h1><p>Application analytics · Data quality · Reporting</p></div>''', unsafe_allow_html=True)
with st.sidebar:
    st.header('Data workspace')
    st.caption('Educational prototype | Synthetic data only')
    uploaded = st.file_uploader('Upload sample CSV', type=['csv'])
    if SAMPLE.is_file():
        st.download_button('Download sample CSV', SAMPLE.read_bytes(), 'sample_beneficiaries.csv', 'text/csv')
    with st.expander('Required CSV columns'):
        st.code('\n'.join(REQUIRED_COLUMNS), language='text')
    st.caption('Do not upload real beneficiary or banking information.')
try:
    raw = pd.read_csv(uploaded if uploaded is not None else SAMPLE, dtype={'application_id':'string','bank_account_last4':'string'})
except Exception as exc:
    st.error(f'Unable to read CSV: {exc}')
    st.stop()
missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
if missing:
    st.error('Missing required columns: ' + ', '.join(missing))
    st.stop()
result = validate_records(raw)
checked, issues, cleaned = (result[k] for k in ('checked','issues','cleaned'))
total = len(raw)
problem = int(checked['has_issue'].sum())
valid = total - problem
duplicates = int(checked['duplicate_id'].sum())
missing_rows = int(checked['missing_required'].sum())
invalid = int(checked['invalid_values'].sum())
score = 100 * valid / total if total else 0
st.caption('Source: uploaded CSV' if uploaded is not None else 'Source: included synthetic sample dataset')
if not total:
    st.warning('The CSV contains no application records.')
for col, label, value in zip(st.columns(4), ['Total applications','Valid records','Records with issues','Duplicate ID rows'], [total,valid,problem,duplicates]):
    col.metric(label, f'{value:,}')
st.subheader('Data quality score')
st.write(f'**{score:.1f}%** of records pass all validation rules.' if total else 'No records to score.')
st.progress(score / 100)
quality = pd.DataFrame({'Issue':['Duplicate IDs','Missing fields','Invalid values'], 'Records':[duplicates,missing_rows,invalid]})
summary = pd.DataFrame({'Metric':['Total records','Valid records','Records with issues','Duplicate ID rows','Rows with missing fields','Rows with invalid values','Valid records (%)'], 'Value':[total,valid,problem,duplicates,missing_rows,invalid,round(score,2) if total else None]})
overview, validation, records, reports = st.tabs(['Overview','Validation','Application records','Downloads'])
with overview:
    left,right = st.columns(2)
    with left:
        st.subheader('Application status')
        counts = raw['application_status'].fillna('Missing').value_counts().rename_axis('Status').reset_index(name='Records')
        fig = px.pie(counts, names='Status', values='Records', hole=.58, color_discrete_sequence=['#0d9488','#2563eb','#f59e0b','#64748b'])
        st.plotly_chart(fig, width='stretch')
    with right:
        st.subheader('Data quality issues')
        fig = px.bar(quality, x='Records', y='Issue', orientation='h', text='Records', color_discrete_sequence=['#0d9488'])
        st.plotly_chart(fig, width='stretch')
        st.caption('Issue categories may overlap.')
    st.subheader('Applications by district')
    districts = raw['district'].fillna('Missing').value_counts().rename_axis('District').reset_index(name='Records')
    st.plotly_chart(px.bar(districts, x='District', y='Records', color_discrete_sequence=['#2563eb']), width='stretch')
with validation:
    st.subheader('Validation report')
    st.write(f'{problem:,} records contain detected issues.')
    if issues.empty:
        st.success('No validation issues detected.')
    else:
        st.dataframe(issues, width='stretch', hide_index=True)
with records:
    st.subheader('Search and filter applications')
    a,b,c = st.columns(3)
    query = a.text_input('Search application ID or applicant name')
    status = b.selectbox('Status', ['All statuses'] + sorted(raw['application_status'].dropna().astype(str).unique().tolist()))
    kind = c.selectbox('Data quality', ['All records','Valid only','Issues only'])
    filtered = checked.copy()
    if query:
        filtered = filtered[filtered['application_id'].astype('string').str.contains(query, case=False, regex=False, na=False) | filtered['applicant_name'].astype('string').str.contains(query, case=False, regex=False, na=False)]
    if status != 'All statuses':
        filtered = filtered[filtered['application_status'].astype('string').eq(status).fillna(False)]
    if kind != 'All records':
        filtered = filtered[filtered['has_issue'].eq(kind == 'Issues only')]
    st.caption(f'Showing {len(filtered):,} of {total:,} records')
    st.dataframe(filtered, width='stretch', hide_index=True)
with reports:
    st.subheader('Export reports')
    st.caption('Reports cover the entire loaded dataset, not just filtered rows.')
    for col,label,frame,name in zip(st.columns(3), ['Validation report','Cleaned records','Quality summary'], [issues,cleaned,summary], ['validation_report.csv','cleaned_records.csv','data_quality_summary.csv']):
        col.download_button(label, frame.to_csv(index=False).encode('utf-8'), name, 'text/csv')
    st.dataframe(summary, width='stretch', hide_index=True)
st.divider()
st.caption('Educational prototype. Rule-based checks do not establish identity, eligibility, payment status or authenticity. Original project: Himangshu Das; dashboard adaptation: Hia Kalita.')
