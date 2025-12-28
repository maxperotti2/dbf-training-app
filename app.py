import re
import tempfile
import os
import pandas as pd
import streamlit as st
from dbfread import DBF

st.set_page_config(page_title="Schede Allenamento", layout="wide")

def clean_text(val):
    if val is None:
        return ""
    s = str(val).replace("\x00", "")
    s = re.sub(r"[\x01-\x08\x0B\x0C\x0E-\x1F]", "", s)
    return s.strip()

def load_dbf_dbt(dbf_bytes, dbt_bytes=None):
    with tempfile.TemporaryDirectory() as tmp:
        dbf_path = os.path.join(tmp, "FILE.DBF")
        open(dbf_path, "wb").write(dbf_bytes)

        if dbt_bytes:
            dbt_path = os.path.join(tmp, "FILE.DBT")
            open(dbt_path, "wb").write(dbt_bytes)

        table = DBF(dbf_path, load=True, char_decode_errors="ignore")
        rows = [{k: clean_text(v) for k, v in r.items()} for r in table]
        return pd.DataFrame(rows)

st.title("📋 Schede di Allenamento")

dbf = st.file_uploader("Carica file .DBF", type=["dbf"])
dbt = st.file_uploader("Carica file .DBT (opzionale)", type=["dbt"])

if dbf:
    df = load_dbf_dbt(dbf.getvalue(), dbt.getvalue() if dbt else None)
    st.success(f"Trovate {len(df)} schede")
    st.dataframe(df)
