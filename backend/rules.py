from backend.state import SYSTEM_STATE

"""
Decision Rules Logic

This module determines the decision status for each district
based on risk and confidence.

Rules:
- Low risk + High confidence → Auto-approved
- Medium risk → Escalated
- High risk + High confidence → Escalated
- High risk + Low confidence → Locked
"""

def evaluate_district(district_name):
    data = SYSTEM_STATE["districts"][district_name]
    risk = data["risk"]
    confidence = data["confidence"]

    # Rule 1: Low risk + high confidence → Auto-approved
    if risk < 0.4 and confidence >= 0.75:
        return "Auto-approved"

    # Rule 2: Medium risk → Escalated
    if 0.4 <= risk < 0.75:
        return "Escalated"

    # Rule 3: High risk + high confidence → Escalated
    if risk >= 0.75 and confidence >= 0.6:
        return "Escalated"

    # Rule 4: High risk + low confidence → Locked
    if risk >= 0.75 and confidence < 0.6:
        return "Locked"

    return "Escalated"


def apply_rules():
    """
    Applies decision rules to all districts and updates their status.
    """
    for name in SYSTEM_STATE["districts"]:
        new_status = evaluate_district(name)
        SYSTEM_STATE["districts"][name]["status"] = new_status

    return SYSTEM_STATE
