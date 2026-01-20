from datetime import datetime
from backend.state import SYSTEM_STATE


def _generate_hash(district, action):
    base = f"{district}-{action}-{datetime.now().timestamp()}"
    return str(abs(hash(base)))[:10]


def log_event(district, action, rule="N/A"):
    """
    Logs a system or human action in a readable, immutable format.
    """
    timestamp = datetime.now().strftime("%H:%M:%S")

    log_entry = {
        "timestamp": timestamp,
        "district": district,
        "action": action,
        "rule": rule,
        "hash": _generate_hash(district, action)
    }

    SYSTEM_STATE["audit_logs"].append(log_entry)


# ========== SEMANTIC HELPERS ==========

def log_stress_injection(failure_type):
    log_event("SYSTEM", f"Stress Test Injected: {failure_type}", rule="SIM-01")


def log_escalation_created(district, reason):
    log_event(district, f"Escalation Created: {reason}", rule="GOV-ESC")


def log_lock_applied(district):
    log_event(district, "Execution Locked by Governance", rule="GOV-LOCK")


def log_human_approval(district):
    log_event(district, "Human Approval Granted", rule="HUM-APP")


def log_human_override(district):
    log_event(district, "Human Override Applied", rule="HUM-OVR")


def log_resolution(district):
    log_event(district, "Escalation Resolved", rule="HUM-RES")
