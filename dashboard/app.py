"""Streamlit dashboard visualizing PQC migration progress.

Run with: streamlit run dashboard/app.py
"""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

st.set_page_config(page_title="PQC Migration Tracker", layout="wide")


@st.cache_data
def load_data():
    agencies = pd.read_csv(DATA_DIR / "agency_status.csv")
    vendors = pd.read_csv(DATA_DIR / "vendor_support.csv")
    national = pd.read_csv(DATA_DIR / "national_policy.csv")
    return agencies, vendors, national


agencies, vendors, national = load_data()

st.title("Post-Quantum Cryptography Migration Tracker")
st.caption(
    "Tracking the global transition to PQC against NIST FIPS 203/204/205 "
    "and NSM-10 / OMB M-23-02 deadlines. See sources.md for citations."
)

tab_agencies, tab_vendors, tab_national = st.tabs(
    ["US Federal Agencies", "Vendor / TLS Support", "National Policy"]
)

with tab_agencies:
    st.subheader("Agency migration status")

    status_order = ["Not Started", "Planning", "In Progress", "Complete"]
    status_counts = (
        agencies["status"].value_counts().reindex(status_order).fillna(0)
    )
    st.bar_chart(status_counts)

    behind_schedule = agencies[
        (agencies["status"].isin(["Not Started", "Planning"]))
        & (agencies["fips203_adoption_target"].astype(str).str.isnumeric())
        & (agencies["fips203_adoption_target"].astype(int) <= 2030)
    ]
    if not behind_schedule.empty:
        st.warning(
            f"{len(behind_schedule)} agencies have a 2030-or-earlier target "
            "but have not started or are only in planning."
        )

    st.dataframe(agencies, use_container_width=True)

with tab_vendors:
    st.subheader("TLS / crypto library PQC support")

    support_cols = ["fips203_mlkem", "fips204_mldsa", "fips205_slhdsa"]
    coverage = (
        vendors[support_cols]
        .apply(lambda col: (col == "Yes").sum())
        .rename({
            "fips203_mlkem": "FIPS 203 (ML-KEM)",
            "fips204_mldsa": "FIPS 204 (ML-DSA)",
            "fips205_slhdsa": "FIPS 205 (SLH-DSA)",
        })
    )
    st.bar_chart(coverage)
    st.dataframe(vendors, use_container_width=True)

with tab_national:
    st.subheader("National policy timelines")
    st.dataframe(national, use_container_width=True)

    timeline = national[
        national["classical_deprecation_target"].astype(str).str.isnumeric()
    ].copy()
    timeline["classical_deprecation_target"] = timeline[
        "classical_deprecation_target"
    ].astype(int)
    st.bar_chart(
        timeline.set_index("country_or_bloc")["classical_deprecation_target"]
    )

st.divider()
st.caption(
    "Every data point is sourced from a public document and cited in "
    "sources.md. No data point is estimated without being explicitly "
    "marked as such."
)
