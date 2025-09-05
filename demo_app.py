import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Shylock — Borrower Demo", page_icon="💸", layout="centered")

# --------- Small helper UI header ---------
st.markdown(
    '''
    <style>
      .wordmark {font-family: Georgia, Garamond, serif; font-weight:700; font-size: 38px; line-height:1;}
      .shy { color:#00B050; } .on { color:#E32636; }
      .tag { color: rgba(0,0,0,.7); font-size:14px; margin-top:2px;}
      .header { display:flex; flex-direction:column; align-items:flex-start; border-bottom:1px solid rgba(0,0,0,.08); padding-bottom:.5rem; margin-bottom:1rem;}
      .container { max-width: 980px; margin: 0 auto;}
    </style>
    <div class="container header">
      <div class="wordmark"><span class="shy">Shylock</span> <span class="on">Online</span></div>
      <div class="tag">Borrower portal (demo) — read-only</div>
    </div>
    ''',
    unsafe_allow_html=True
)

# --------- Demo data loading (precomputed) ---------
TOKENS = {
    "DEMO1": {
        "loan_name": "Personal Loan — Example A",
        "borrower_name": "Jordan Example",
        "lender_name": "Acme Lending",
        "annual_rate": 6.0,
        "principal": 12000.0,
        "ledger_csv": "sample_data/ledger_demo1.csv"
    },
    "DEMO2": {
        "loan_name": "Car Loan — Example B",
        "borrower_name": "Taylor Example",
        "lender_name": "Acme Lending",
        "annual_rate": 8.5,
        "principal": 9000.0,
        "ledger_csv": "sample_data/ledger_demo2.csv"
    },
}

qp = st.query_params
role = qp.get("role", "borrower")
token = qp.get("token", "")

if role != "borrower" or token not in TOKENS:
    st.info("Provide a borrower link, e.g.:  \n`?role=borrower&token=DEMO1`")
    st.write("Available demo tokens: `DEMO1`, `DEMO2`")
    st.stop()

meta = TOKENS[token]
st.subheader(f"📋 {meta['loan_name']}")
st.caption(f"Borrower: **{meta['borrower_name']}**  •  Lender: **{meta['lender_name']}**  •  APR: {meta['annual_rate']:.3f}%")

csv_path = Path(meta["ledger_csv"])
if not csv_path.exists():
    st.error("Demo ledger file not found.")
    st.stop()

df = pd.read_csv(csv_path)
# Basic formatting for display
date_cols = [c for c in df.columns if "Date" in c]
for c in date_cols:
    try:
        df[c] = pd.to_datetime(df[c]).dt.date
    except Exception:
        pass

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.download_button("⬇️ Download CSV", data=csv_path.read_bytes(), file_name=csv_path.name, mime="text/csv")
st.info("This is a static demo. The full app with live data and calculations is available in the private repo.")
