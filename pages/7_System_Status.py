import streamlit as st

from backend.layout import render_top_bar
from backend.components import status_pill, alert_banner
from backend.state import SYSTEM_STATE
from backend.governance import apply_governance

st.title("Live System Monitor")
render_top_bar()

st.caption("Real-time health, safety, and governance state of the AI system")
st.info("All indicators on this page update automatically based on system behavior.")

st.divider()

# Refresh state
apply_governance()

escalations = SYSTEM_STATE["escalations"]
locks = SYSTEM_STATE["locks"]
trust_index = SYSTEM_STATE["trust_index"]

num_escalations = len(escalations)
num_locks = len(locks)

# Determine execution state
if num_locks > 0:
    execution_state = "Locked"
elif num_escalations > 0:
    execution_state = "Restricted"
else:
    execution_state = "Normal"

# Determine mode
if num_locks > 0:
    system_mode = "Fail-safe Mode"
elif num_escalations > 0:
    system_mode = "Human Review Mode"
else:
    system_mode = "Autonomous Mode"

# Global banner
if num_locks > 0:
    alert_banner("Critical safety locks active. System execution is blocked.", level="danger")
elif num_escalations > 0:
    alert_banner("System requires human approvals for some decisions.", level="warning")
else:
    alert_banner("System operating normally. No active governance restrictions.", level="success")

st.divider()

# System State
st.markdown("### System State")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Operating Mode**")
    status_pill(system_mode, "locked" if num_locks > 0 else "medium" if num_escalations > 0 else "low")

with col2:
    st.markdown("**Execution State**")
    status_pill(execution_state, "locked" if execution_state == "Locked" else "medium" if execution_state == "Restricted" else "low")

with col3:
    st.markdown("**Trust Index**")
    status_pill(trust_index, "safe" if trust_index > 0.7 else "medium")

st.divider()

# Safety Controls
st.markdown("### Active Safety Controls")

colA, colB, colC, colD = st.columns(4)

with colA:
    st.markdown("**System Locks**")
    status_pill(f"{num_locks} Active", "locked" if num_locks > 0 else "low")

with colB:
    st.markdown("**Escalations**")
    status_pill(f"{num_escalations} Active", "medium" if num_escalations > 0 else "low")

with colC:
    st.markdown("**Human Control**")
    status_pill("Required" if num_escalations > 0 else "Not Required", "medium" if num_escalations > 0 else "low")

with colD:
    st.markdown("**Fail-safe**")
    status_pill("Armed", "low")

st.divider()

# Governance Modules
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

st.markdown("### Interpretation")

if num_locks > 0:
    st.info("System has entered a fail-safe state due to high-risk conditions.")
elif num_escalations > 0:
    st.info("Some decisions require manual review before execution.")
else:
    st.info("All decisions are safe for autonomous execution.")
