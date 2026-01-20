import streamlit as st
from datetime import datetime

def render_top_bar():
    bar = st.container()
    with bar:
        col1, col2, col3, col4 = st.columns([5, 2, 2, 2])

        with col1:
            st.markdown("### Governed AI Infrastructure Console")

        with col2:
            st.markdown("**Mode:** Demo")

        with col3:
            st.markdown("**System:** Healthy")

        with col4:
            now = datetime.now().strftime("%H:%M:%S")
            st.markdown(f"**Time:** {now}")

    st.divider()
