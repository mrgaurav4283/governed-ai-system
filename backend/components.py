import streamlit as st

def kpi_card(title, value, subtitle="", status="neutral"):
    color_map = {
        "safe": "#E8F5E9",
        "warning": "#FFF8E1",
        "danger": "#FDECEA",
        "info": "#E3F2FD",
        "neutral": "#F5F5F5"
    }

    bg_color = color_map.get(status, "#F5F5F5")

    st.markdown(
        f"""
        <div style="
            background-color: {bg_color};
            padding: 16px;
            border-radius: 10px;
            border: 1px solid #E0E0E0;
        ">
            <div style="font-size: 14px; color: #555;">{title}</div>
            <div style="font-size: 28px; font-weight: 600;">{value}</div>
            <div style="font-size: 12px; color: #777;">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
def status_pill(label, level="info"):
    color_map = {
        "low": "#E8F5E9",
        "medium": "#FFF8E1",
        "high": "#FDECEA",
        "critical": "#FFCDD2",
        "locked": "#ECEFF1",
        "info": "#E3F2FD"
    }

    text_map = {
        "low": "#2E7D32",
        "medium": "#F9A825",
        "high": "#C62828",
        "critical": "#B71C1C",
        "locked": "#37474F",
        "info": "#1565C0"
    }

    bg = color_map.get(level, "#E3F2FD")
    fg = text_map.get(level, "#1565C0")

    st.markdown(
        f"""
        <span style="
            background-color: {bg};
            color: {fg};
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 500;
        ">
            {label}
        </span>
        """,
        unsafe_allow_html=True
    )
def alert_banner(message, level="info"):
    color_map = {
        "info": "#E3F2FD",
        "warning": "#FFF8E1",
        "danger": "#FDECEA",
        "success": "#E8F5E9"
    }

    bg = color_map.get(level, "#E3F2FD")

    st.markdown(
        f"""
        <div style="
            background-color: {bg};
            padding: 12px 16px;
            border-radius: 8px;
            border: 1px solid #E0E0E0;
            font-size: 14px;
        ">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )
def badge(label, level="info"):
    color_map = {
        "low": "#E8F5E9",
        "medium": "#FFF8E1",
        "high": "#FDECEA",
        "critical": "#FFCDD2",
        "locked": "#ECEFF1",
        "info": "#E3F2FD"
    }

    text_map = {
        "low": "#2E7D32",
        "medium": "#F9A825",
        "high": "#C62828",
        "critical": "#B71C1C",
        "locked": "#37474F",
        "info": "#1565C0"
    }

    bg = color_map.get(level, "#E3F2FD")
    fg = text_map.get(level, "#1565C0")

    return f"""
    <span style="
        background-color: {bg};
        color: {fg};
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 500;
    ">
        {label}
    </span>
    """
