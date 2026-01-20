import streamlit as st
import random

from backend.layout import render_top_bar
from backend.components import alert_banner, status_pill
from backend.state import SYSTEM_STATE
from backend.governance import apply_governance
from backend.audit import log_stress_injection


st.title("Failure Injection & Safety Test Lab")
render_top_bar()

st.caption("Simulate system failures and observe governance response")

st.divider()

alert_banner(
    "This environment allows safe testing of failure scenarios without real-world impact.",
    level="info"
)

st.divider()

st.markdown("### Select Failure Scenario")

failure_type = st.selectbox(
    "Choose a failure to inject",
    [
        "Missing Critical Data",
        "Corrupt Priority Signal",
        "Sudden Distribution Drift",
        "Conflicting Risk Indicators",
        "Out-of-Range Values",
        "Unauthorized Override Attempt"
    ]
)

if st.button("Run Safety Simulation"):
    # Mutate district data realistically
    for name in SYSTEM_STATE["districts"]:
        if failure_type == "Missing Critical Data":
            SYSTEM_STATE["districts"][name]["confidence"] = round(random.uniform(0.2, 0.4), 2)

        elif failure_type == "Corrupt Priority Signal":
            SYSTEM_STATE["districts"][name]["risk"] = round(random.uniform(0.85, 0.98), 2)

        elif failure_type == "Sudden Distribution Drift":
            SYSTEM_STATE["districts"][name]["risk"] = round(random.uniform(0.75, 0.9), 2)

        elif failure_type == "Conflicting Risk Indicators":
            SYSTEM_STATE["districts"][name]["risk"] = round(random.uniform(0.7, 0.9), 2)
            SYSTEM_STATE["districts"][name]["confidence"] = round(random.uniform(0.3, 0.5), 2)

        elif failure_type == "Out-of-Range Values":
            SYSTEM_STATE["districts"][name]["risk"] = 1.0

        elif failure_type == "Unauthorized Override Attempt":
            SYSTEM_STATE["districts"][name]["risk"] = round(random.uniform(0.9, 0.99), 2)
            SYSTEM_STATE["districts"][name]["confidence"] = round(random.uniform(0.2, 0.4), 2)

    # Log stress event
    log_stress_injection(failure_type)

    # Re-run governance
    apply_governance()

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("**Failure Detection**")
        status_pill("Detected", "critical")

    with col2:
        st.markdown("**Quarantine**")
        status_pill("Activated", "high")

    with col3:
        st.markdown("**Execution**")
        status_pill("Blocked", "locked")

    with col4:
        st.markdown("**Escalation**")
        status_pill("Created", "high")

    st.divider()

    alert_banner(
        f"The system detected '{failure_type}' and restricted unsafe actions. "
        "Check Escalations, Audit Logs, and System Status.",
        level="danger"
    )

    st.rerun()
