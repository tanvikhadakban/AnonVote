import streamlit as st
import os

from backend.database import read_logs, append_log


# Page Configuration
st.set_page_config(
    page_title="System Logs – AnonVote",
    layout="wide"
)


# Load CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

append_log("Logs page opened")


# Page Title
st.title("System Logs")
st.write("This section shows recorded system events for audit and debugging purposes.")
st.markdown("---")


# Read Log File
logs = read_logs()

if not logs.strip():
    st.warning("No logs are currently available.")
else:
    st.subheader("Log History")
    st.text_area("System Log Output", logs, height=400)


# Log Control Buttons
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    if st.button("Refresh Logs", use_container_width=True):
        st.rerun()

with col2:
    if st.button("Clear Logs", use_container_width=True):
        open("data/log.txt", "w").close()
        append_log("Log file cleared")
        st.success("Log file has been cleared.")
        st.rerun()


# Footer
st.markdown("---")
st.write("All system operations and vote-related actions are recorded in this log file.")
