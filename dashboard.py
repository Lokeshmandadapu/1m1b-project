import streamlit as st
import pandas as pd
from generate_risk_scores import generate_scores, append_to_csv
import os

st.title("🌍 ESG Risk Assessment Dashboard")

# Add new company report
st.subheader("➕ Add New Company Report")
new_name = st.text_input("Company Name")
new_text = st.text_area("Paste Company Report Text")

if st.button("Analyze & Save"):
    if new_name and new_text:
        result = generate_scores(new_name, new_text)
        append_to_csv(result)
        st.success(f"Added {new_name} to database!")
    else:
        st.warning("Please enter both company name and report text.")

# Load existing data
if os.path.exists("risk_scores.csv") and os.path.getsize("risk_scores.csv") > 0:
    df = pd.read_csv("risk_scores.csv")

    # Select company
    company = st.selectbox("Select a Company", df["Company"].unique())
    data = df[df["Company"] == company].iloc[0]

    # Display scores
    st.subheader("📊 ESG Risk Scores")
    st.metric("Environmental", data["Environmental"])
    st.metric("Social", data["Social"])
    st.metric("Governance", data["Governance"])
    st.metric("Total Risk Score", data["Total Risk Score"])

    # High-risk excerpts
    st.subheader("⚠️ High-Risk Excerpts")
    for category, sentence in eval(data["High-Risk Excerpts"]):
        st.markdown(f"**{category}**: {sentence}")

    # Bar chart
    st.subheader("📈 Risk Category Breakdown")
    st.bar_chart({
        "Environmental": data["Environmental"],
        "Social": data["Social"],
        "Governance": data["Governance"]
    })
else:
    st.info("No company data yet. Add a report above to get started.")
