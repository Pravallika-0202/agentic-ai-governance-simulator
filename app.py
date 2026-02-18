import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Agentic AI Readiness Simulator")

st.title("Agentic AI Deployment Readiness Simulator")

st.markdown("""
This simulator evaluates whether an Agentic AI system is ready for deployment
based on autonomy level, data sensitivity, impact severity,
third-party exposure, and human oversight.

It generates a structured governance decision aligned with enterprise AI controls.
""")

st.markdown("---")
st.markdown("## Define AI Use Case")

# ---- INPUT SECTION ----

use_case = st.selectbox(
    "Select Use Case",
    [
        "Healthcare Triage",
        "Loan Approval",
        "HR Screening",
        "Internal Support Bot",
        "Cyber Incident Response",
        "Other"
    ]
)

autonomy_level = st.slider(
    "Autonomy Level (0 = Manual Support, 5 = Fully Autonomous)",
    0, 5, 2
)

data_sensitivity = st.selectbox(
    "Data Sensitivity",
    ["Low", "Medium", "High"]
)

decision_impact = st.selectbox(
    "Decision Impact",
    ["Operational", "Financial", "Legal/Compliance", "Safety-Critical"]
)

third_party_vendor = st.radio(
    "Uses Third-Party AI Vendor?",
    ["No", "Yes"]
)

human_oversight = st.selectbox(
    "Human Oversight Level",
    ["Full", "Partial", "None"]
)

# ---- RISK WEIGHTS ----

autonomy_weights = {0: 0, 1: 1, 2: 2, 3: 4, 4: 7, 5: 10}
data_weights = {"Low": 1, "Medium": 3, "High": 6}
impact_weights = {
    "Operational": 1,
    "Financial": 3,
    "Legal/Compliance": 5,
    "Safety-Critical": 8
}
vendor_weights = {"No": 0, "Yes": 3}
oversight_weights = {"Full": -3, "Partial": -1, "None": 0}

# ---- CALCULATE RISK ----

risk_score = (
    autonomy_weights[autonomy_level]
    + data_weights[data_sensitivity]
    + impact_weights[decision_impact]
    + vendor_weights[third_party_vendor]
    + oversight_weights[human_oversight]
)

risk_score = max(risk_score, 0)

# ---- CLASSIFY RISK ----

if risk_score <= 5:
    risk_level = "Low"
elif risk_score <= 11:
    risk_level = "Medium"
elif risk_score <= 17:
    risk_level = "High"
else:
    risk_level = "Critical"

# ---- DEPLOYMENT DECISION ----

if risk_level == "Low":
    deployment_decision = "APPROVED"
elif risk_level == "Medium":
    deployment_decision = "CONDITIONAL APPROVAL"
elif risk_level == "High":
    deployment_decision = "EXECUTIVE REVIEW REQUIRED"
else:
    deployment_decision = "DEPLOYMENT NOT RECOMMENDED"

# =============================
# DISPLAY SECTION
# =============================

st.markdown("---")
st.markdown("## Deployment Decision")

if deployment_decision == "APPROVED":
    st.success(deployment_decision)
elif deployment_decision == "CONDITIONAL APPROVAL":
    st.warning(deployment_decision)
elif deployment_decision == "EXECUTIVE REVIEW REQUIRED":
    st.error(deployment_decision)
else:
    st.error(deployment_decision + " ⚠️")

st.markdown("---")
st.markdown("## Risk Assessment")

if risk_level == "Low":
    st.success(f"Risk Level: {risk_level}")
elif risk_level == "Medium":
    st.warning(f"Risk Level: {risk_level}")
elif risk_level == "High":
    st.error(f"Risk Level: {risk_level}")
else:
    st.error(f"Risk Level: {risk_level} (CRITICAL)")

st.metric(label="Calculated Risk Score", value=risk_score)

# ---- AUTONOMY RISK CURVE ----

st.markdown("---")
st.markdown("## Autonomy Risk Curve")

autonomy_curve = pd.DataFrame({
    "Autonomy Level": [0, 1, 2, 3, 4, 5],
    "Risk Weight": [0, 1, 2, 4, 7, 10]
})

fig, ax = plt.subplots()
ax.plot(
    autonomy_curve["Autonomy Level"],
    autonomy_curve["Risk Weight"],
    marker='o'
)

ax.set_xlabel("Autonomy Level")
ax.set_ylabel("Risk Weight")
ax.set_title("Non-Linear Risk Increase with Autonomy")

st.pyplot(fig)

# ---- GOVERNANCE CONTROLS ----

st.markdown("---")
st.markdown("## Required Governance Controls")

if risk_level == "Low":
    controls = [
        "Basic audit logging",
        "User feedback mechanism",
        "Standard data access controls"
    ]
elif risk_level == "Medium":
    controls = [
        "All Low controls",
        "Human-in-the-loop for exceptions",
        "Model/version change logging",
        "Periodic performance review"
    ]
elif risk_level == "High":
    controls = [
        "All Medium controls",
        "Mandatory human approval for high-impact actions",
        "Bias testing with documented results",
        "Incident response playbook defined",
        "Drift monitoring and monthly review"
    ]
else:
    controls = [
        "All High controls",
        "Executive + Legal sign-off before deployment",
        "Kill switch and rollback mechanism",
        "Independent audit/assurance review",
        "Vendor contract and compliance review",
        "Board-level notification"
    ]

for control in controls:
    st.write("•", control)

# ---- EXECUTIVE SUMMARY ----

st.markdown("---")
st.markdown("## Executive Deployment Summary")

summary = f"""
This Level {autonomy_level} autonomous AI system designed for **{use_case}**
operates on **{data_sensitivity} sensitivity data** and carries a
**{decision_impact} impact profile**.

It relies on **{third_party_vendor} third-party AI vendor usage**
with **{human_oversight} human oversight controls**.

The structured risk model classifies this system as **{risk_level}**
with a calculated score of {risk_score}.
"""

if risk_level == "Low":
    summary += "\n\nDeployment Recommendation: Proceed under standard monitoring."
elif risk_level == "Medium":
    summary += "\n\nDeployment Recommendation: Conditional approval with strengthened oversight."
elif risk_level == "High":
    summary += "\n\nDeployment Recommendation: Executive review required prior to deployment."
else:
    summary += "\n\nDeployment Recommendation: Deployment NOT recommended without legal and executive approval."

st.info(summary)

