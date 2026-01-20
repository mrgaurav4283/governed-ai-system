import streamlit as st

st.set_page_config(
    page_title="Governed AI Decision System",
    layout="wide"
)

st.sidebar.title("Navigation")

pages = {
    "Dashboard": "pages/1_Dashboard.py",
    "District Lookup": "pages/2_District_Lookup.py",
    "Governance Panel": "pages/3_Governance_Panel.py",
    "Escalations": "pages/4_Escalations.py",
    "Audit Logs": "pages/5_Audit_Logs.py",
    "Stress Test Simulator": "pages/6_Stress_Test_Simulator.py",
    "System Status": "pages/7_System_Status.py",
}

selection = st.sidebar.radio("Go to", list(pages.keys()))

with open(pages[selection], "r", encoding="utf-8") as f:
    exec(f.read())
