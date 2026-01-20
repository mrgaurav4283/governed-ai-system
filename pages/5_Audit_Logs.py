import streamlit as st
import pandas as pd

from backend.layout import render_top_bar
from backend.components import alert_banner
from backend.state import SYSTEM_STATE
from backend.governance import apply_governance


st.title("Audit & Compliance Ledger")
render_top_bar()

st.caption("Every system and human action is logged, immutable, and traceable")
st.info("This ledger shows a full history of decisions and interventions.")

st.divider()

# Refresh system state
apply_governance()

logs = SYSTEM_STATE["audit_logs"]

st.metric("Total Logged Events", len(logs))

st.divider()

if len(logs) == 0:
    alert_banner("No audit events yet. All system actions will be logged here.", level="info")
    st.stop()

# Show newest first
rows = []
for log in reversed(logs[-100:]):
    rows.append([
        log["timestamp"],
        log["district"],
        log["action"],
        log["rule"],
        log["hash"]
    ])

df = pd.DataFrame(
    rows,
    columns=["Time", "Entity", "Action", "Rule", "Hash"]
)

st.dataframe(df, use_container_width=True)

st.divider()

alert_banner(
    "This system enforces accountability by design. No decision can bypass governance.",
    level="success"
)
