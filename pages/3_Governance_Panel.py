import streamlit as st

from backend.layout import render_top_bar
from backend.components import status_pill, alert_banner
from backend.state import SYSTEM_STATE
from backend.governance import apply_governance


st.title("Governance Control Panel")
render_top_bar()

st.caption("Live governance and safety enforcement status")

st.divider()

# Refresh state
apply_governance()

escalations = SYSTEM_STATE["escalations"]
locks = SYSTEM_STATE["locks"]
trust_index = SYSTEM_STATE["trust_index"]

num_escalations = len(escalations)
num_locks = len(locks)

# Global state message
if num_locks > 0:
    alert_banner("System is in RESTRICTED MODE due to active locks.", level="danger")
elif num_escalations > 0:
    alert_banner("System is under HUMAN REVIEW due to escalations.", level="warning")
else:
    alert_banner("All governance checks passed. System operating normally.", level="success")

st.divider()

st.markdown("### Governance Signals")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("**Escalations**")
    status_pill(f"{num_escalations} Active", "high" if num_escalations > 0 else "low")

with col2:
    st.markdown("**System Locks**")
    status_pill(f"{num_locks} Active", "locked" if num_locks > 0 else "low")

with col3:
    st.markdown("**Human Control**")
    status_pill("Required" if num_escalations > 0 else "Not Required", "medium" if num_escalations > 0 else "low")

with col4:
    st.markdown("**Trust Index**")
    status_pill(trust_index, "safe" if trust_index > 0.7 else "medium")

st.divider()

st.markdown("### Governance Modules")

left, right = st.columns(2)

with left:
    st.write("• Rule Engine: Active")
    st.write("• Risk Gating: Active")
    st.write("• Escalation Manager: Active")
    st.write("• Human-in-the-loop: Enabled")

with right:
    st.write("• Audit Logger: Active")
    st.write("• Lock Manager: Active")
    st.write("• Drift Detection: Active")
    st.write("• Fail-safe Mode: Armed")

st.divider()

st.markdown("### System Interpretation")

if num_locks > 0:
    st.info("Some decisions are locked due to high risk and low confidence.")
elif num_escalations > 0:
    st.info("Some decisions require manual human approval.")
else:
    st.info("All decisions are currently safe for autonomous execution.")
