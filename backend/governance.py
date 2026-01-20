from backend.state import (
    SYSTEM_STATE,
    add_escalation,
    add_lock,
    clear_escalations,
    recalculate_trust
)
from backend.rules import apply_rules
from backend.audit import log_escalation_created, log_lock_applied


def apply_governance():
    """
    Applies governance after rules are evaluated.
    This function:
    - Clears old escalations
    - Applies new escalations based on status
    - Applies locks
    - Logs everything
    - Recalculates trust
    """

    # Apply rules first
    apply_rules()

    # Reset governance outputs
    clear_escalations()
    SYSTEM_STATE["locks"].clear()

    for name, data in SYSTEM_STATE["districts"].items():
        status = data["status"]
        risk = data["risk"]
        confidence = data["confidence"]

        # Escalation rule
        if status == "Escalated":
            reason = f"Risk={round(risk,2)}, Confidence={round(confidence,2)}"
            add_escalation(
                district=name,
                reason="High or ambiguous risk detected",
                rule="GOV-ESC-01",
                locked=False
            )
            log_escalation_created(name, reason)

        # Lock rule
        if status == "Locked":
            reason = f"Risk={round(risk,2)}, Confidence={round(confidence,2)}"
            add_escalation(
                district=name,
                reason="High risk with low confidence",
                rule="GOV-LOCK-01",
                locked=True
            )
            add_lock(name, "Unsafe to execute autonomously")
            log_lock_applied(name)

    # Recalculate trust after governance
    recalculate_trust()

    return SYSTEM_STATE


def is_human_approval_required(district_name):
    status = SYSTEM_STATE["districts"][district_name]["status"]
    return status in ["Escalated", "Locked"]
