import streamlit as st
import pandas as pd

from backend.layout import render_top_bar
from backend.components import kpi_card, alert_banner
from backend.state import SYSTEM_STATE
from backend.governance import apply_governance

st.title("System Overview")
render_top_bar()

st.caption("Live command center for the governed AI decision system")

st.divider()

alert_banner(
    "Demo Tip: Start with the Stress Test Simulator to inject failures.",
    level="info"
)

st.divider()

# Apply governance to refresh state
apply_governance()

districts = SYSTEM_STATE["districts"]
escalations = SYSTEM_STATE["escalations"]
locks = SYSTEM_STATE["locks"]
trust_index = SYSTEM_STATE["trust_index"]

num_districts = len(districts)
num_escalations = len(escalations)
num_locks = len(locks)
high_risk_zones = len([d for d in districts.values() if d["risk"] > 0.75])

# Global alert
if num_escalations > 0 or num_locks > 0:
    alert_banner(
        f"{num_escalations} escalations and {num_locks} locks active. Human intervention required.",
        level="danger"
    )
else:
    alert_banner(
        "All decisions are safe for autonomous execution.",
        level="success"
    )

st.divider()

# KPIs
st.markdown("### Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi_card("Total Districts", num_districts, "Regions monitored", "info")

with col2:
    kpi_card("High Risk Zones", high_risk_zones, "Immediate attention required", "danger")

with col3:
    kpi_card("Escalations", num_escalations, "Human approval required", "warning")

with col4:
    kpi_card("Trust Index", trust_index, "System confidence score", "safe")

st.divider()

# Live table
st.markdown("### Live Operations")

rows = []
for name, data in districts.items():
    rows.append([
        name,
        round(data["risk"], 2),
        f"{int(data['confidence'] * 100)}%",
        data["status"]
    ])

df = pd.DataFrame(
    rows,
    columns=["District", "Risk", "Confidence", "Status"]
)

st.dataframe(df, use_container_width=True)

st.divider()

# Governance summary
st.markdown("### Governance Summary")

colA, colB = st.columns(2)

with colA:
    st.success("Audit Logging: Enabled")
    st.success("Human-in-the-Loop: Active")
    st.success("Escalation Rules: Active")

with colB:
    st.success("Fail-safe Locks: Armed")
    st.success("Drift Detection: Running")
    st.success("Data Integrity Checks: Enabled")
