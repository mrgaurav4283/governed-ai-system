import streamlit as st
import pandas as pd

from backend.layout import render_top_bar
from backend.components import alert_banner
from backend.state import SYSTEM_STATE, resolve_escalation
from backend.governance import apply_governance
from backend.audit import log_human_approval, log_human_override


st.title("Escalation & Human Intervention Center")
render_top_bar()

st.caption("Cases requiring manual review and safety approval")
st.info("Demo Tip: Resolve an escalation here to see the system unlock in real time.")

st.divider()

# Refresh state
apply_governance()

escalations = SYSTEM_STATE["escalations"]

active_escalations = len(escalations)
locked_decisions = len([e for e in escalations if e["locked"]])
pending_reviews = active_escalations

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Active Escalations", active_escalations)

with col2:
    st.metric("Locked Decisions", locked_decisions)

with col3:
    st.metric("Pending Human Reviews", pending_reviews)

st.divider()

if len(escalations) == 0:
    alert_banner("No active escalations. All decisions are currently safe.", level="success")
    st.stop()

st.markdown("### Active Escalations")

rows = []
for e in escalations:
    rows.append([
        e["district"],
        e["reason"],
        e["status"],
        "Locked" if e["locked"] else "Unlocked",
        e["timestamp"]
    ])

df = pd.DataFrame(
    rows,
    columns=["District", "Reason", "Status", "Execution", "Time"]
)

st.dataframe(df, use_container_width=True)

st.divider()

st.markdown("### Human Actions")

for e in list(escalations):
    with st.expander(f"Review — {e['district']}"):
        st.write(f"**Reason:** {e['reason']}")
        st.write(f"**Rule:** {e['rule']}")
        st.write(f"**Status:** {e['status']}")
        st.write(f"**Locked:** {'Yes' if e['locked'] else 'No'}")

        colA, colB = st.columns(2)

        with colA:
            if st.button(f"Approve — {e['district']}"):
                resolve_escalation(e["district"])
                log_human_approval(e["district"])
                st.success(f"Human approval granted for {e['district']}.")
                st.rerun()

        with colB:
            if st.button(f"Override — {e['district']}"):
                resolve_escalation(e["district"])
                log_human_override(e["district"])
                st.warning(f"Human override applied for {e['district']}.")
                st.rerun()

st.divider()

alert_banner(
    "All escalated decisions require explicit human review before execution.",
    level="warning"
)
