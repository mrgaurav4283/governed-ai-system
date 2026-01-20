import streamlit as st

from backend.layout import render_top_bar
from backend.components import kpi_card, status_pill, alert_banner
from backend.state import SYSTEM_STATE, resolve_escalation
from backend.governance import apply_governance, is_human_approval_required
from backend.audit import log_event, log_human_approval, log_human_override

st.title("District Decision Console")
render_top_bar()

st.caption("Analyze, govern, and intervene in district-level AI decisions")
st.info("Demo Tip: Approve or override an escalated district to see the system react.")

st.divider()

# Refresh system state
apply_governance()

districts = list(SYSTEM_STATE["districts"].keys())
selected_district = st.selectbox("Select a district", districts)

district_data = SYSTEM_STATE["districts"][selected_district]
risk = district_data["risk"]
confidence = district_data["confidence"]
status = district_data["status"]

# Log view
if "last_logged" not in st.session_state:
    st.session_state.last_logged = None

if st.session_state.last_logged != (selected_district, status):
    log_event(selected_district, f"Viewed district: {status}")
    st.session_state.last_logged = (selected_district, status)

# Risk summary
st.markdown("### Risk Summary")

col1, col2, col3 = st.columns(3)

with col1:
    kpi_card(
        "Risk Score",
        round(risk, 2),
        "Predicted impact level",
        "danger" if risk > 0.75 else "safe"
    )

with col2:
    kpi_card(
        "Confidence",
        f"{int(confidence * 100)}%",
        "Model certainty",
        "info"
    )

with col3:
    st.markdown("**Current Status**")
    if status == "Locked":
        status_pill("Locked", "locked")
    elif status == "Escalated":
        status_pill("Escalated", "high")
    else:
        status_pill("Auto-approved", "low")

st.divider()

# AI explanation
st.markdown("### AI Explanation")

if status == "Locked":
    st.info("High risk combined with low confidence triggered a safety lock.")
elif status == "Escalated":
    st.info("Moderate to high risk requires human approval before execution.")
else:
    st.info("Risk is within safe limits. Autonomous execution is allowed.")

st.divider()

# Decision controls
st.markdown("### Decision Controls")

human_required = is_human_approval_required(selected_district)

colA, colB, colC = st.columns(3)

with colA:
    st.markdown("**Autonomous Action**")
    if human_required:
        status_pill("Blocked", "critical")
    else:
        status_pill("Allowed", "low")

with colB:
    st.markdown("**Human Approval**")
    if human_required:
        status_pill("Required", "high")
    else:
        status_pill("Not Required", "low")

with colC:
    st.markdown("**System Lock**")
    if status == "Locked":
        status_pill("Active", "locked")
    else:
        status_pill("Inactive", "low")

st.divider()

# Human actions
if human_required:
    st.markdown("### Human Intervention")

    colX, colY = st.columns(2)

    with colX:
        if st.button("Approve Decision"):
            resolve_escalation(selected_district)
            log_human_approval(selected_district)
            st.success("Decision approved by human.")
            st.rerun()

    with colY:
        if st.button("Override System"):
            resolve_escalation(selected_district)
            log_human_override(selected_district)
            st.warning("Human override applied.")
            st.rerun()

st.divider()

# Safety notice
if human_required:
    alert_banner(
        "This decision is blocked. Human approval is required.",
        level="danger"
    )
else:
    alert_banner(
        "This decision is safe for autonomous execution.",
        level="success"
    )
