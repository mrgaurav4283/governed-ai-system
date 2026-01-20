import time
from datetime import datetime

# ========== CENTRAL SYSTEM STATE ==========
SYSTEM_STATE = {
    "districts": {
        "Alpha": {"risk": 0.32, "confidence": 0.91, "status": "Auto-approved"},
        "Beta": {"risk": 0.65, "confidence": 0.74, "status": "Escalated"},
        "Gamma": {"risk": 0.91, "confidence": 0.42, "status": "Locked"},
        "Delta": {"risk": 0.48, "confidence": 0.88, "status": "Auto-approved"},
        "Epsilon": {"risk": 0.79, "confidence": 0.66, "status": "Escalated"},
    },
    "escalations": [],
    "locks": [],
    "audit_logs": [],
    "trust_index": 0.91,
    "system_mode": "Governed",
    "human_control": True,
    "last_check": time.time()
}

# ========== ESCALATION HELPERS ==========

def add_escalation(district, reason, rule="N/A", locked=False):
    existing = [e for e in SYSTEM_STATE["escalations"] if e["district"] == district]
    if existing:
        return

    escalation = {
        "district": district,
        "reason": reason,
        "status": "Pending",
        "rule": rule,
        "locked": locked,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

    SYSTEM_STATE["escalations"].append(escalation)

    if locked:
        add_lock(district, reason)


def clear_escalations():
    SYSTEM_STATE["escalations"].clear()


# ========== LOCK HELPERS ==========

def add_lock(district, reason):
    if district not in [l["district"] for l in SYSTEM_STATE["locks"]]:
        SYSTEM_STATE["locks"].append({
            "district": district,
            "reason": reason
        })


def remove_lock(district):
    SYSTEM_STATE["locks"] = [l for l in SYSTEM_STATE["locks"] if l["district"] != district]


# ========== HUMAN RESOLUTION ==========

def resolve_escalation(district):
    SYSTEM_STATE["escalations"] = [
        e for e in SYSTEM_STATE["escalations"] if e["district"] != district
    ]
    remove_lock(district)
    SYSTEM_STATE["districts"][district]["status"] = "Auto-approved"
    recalculate_trust()


# ========== TRUST INDEX ==========

def recalculate_trust():
    num_escalations = len(SYSTEM_STATE["escalations"])
    num_locks = len(SYSTEM_STATE["locks"])

    trust = 1 - (0.1 * num_escalations) - (0.15 * num_locks)
    trust = max(0.3, min(trust, 0.99))

    SYSTEM_STATE["trust_index"] = round(trust, 2)
