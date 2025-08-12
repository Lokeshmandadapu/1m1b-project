import json
import os
import pandas as pd

# Load risk terms
with open("risk_terms.json", "r") as f:
    RISK_TERMS = json.load(f)

def generate_scores(company_name, text):
    scores = {"Environmental": 0, "Social": 0, "Governance": 0}
    high_risk_excerpts = []

    for category, terms in RISK_TERMS.items():
        for term in terms:
            if term.lower() in text.lower():
                scores[category] += 1
                high_risk_excerpts.append((category, f"...{term}..."))

    total_score = sum(scores.values())

    return [
        company_name,
        scores["Environmental"],
        scores["Social"],
        scores["Governance"],
        total_score,
        str(high_risk_excerpts)
    ]

def append_to_csv(result, csv_path="risk_scores.csv"):
    columns = ["Company", "Environmental", "Social", "Governance", "Total Risk Score", "High-Risk Excerpts"]

    if not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0:
        df = pd.DataFrame([result], columns=columns)
        df.to_csv(csv_path, index=False)
    else:
        df_existing = pd.read_csv(csv_path)
        df_new = pd.DataFrame([result], columns=columns)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        df_combined.to_csv(csv_path, index=False)
