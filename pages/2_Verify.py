import streamlit as st
import os
import pandas as pd

from backend.utils import hash_ciphertext
from backend.database import load_votes, append_log


# Page Configuration
st.set_page_config(
    page_title="Verify Vote – AnonVote",
    layout="wide"
)


# Load CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()



# Main Title
st.title("Verify Your Vote")
st.write("Enter your receipt to check whether your encrypted vote is stored in the ledger.")
st.markdown("---")


# Receipt Input
st.subheader("Enter Receipt Code")

receipt_input = st.text_input(
    "Receipt (16 characters):",
    placeholder="Example: 4fa29b8c3d1ef002"
).strip()



# Verify Receipt
if st.button("Verify Receipt", use_container_width=True):

    if len(receipt_input) != 16:
        st.warning("Receipt must be exactly 16 characters.")
        append_log(f"Invalid receipt format: {receipt_input}")

    else:
        votes = load_votes()
        found = False

        for entry in votes:

            if isinstance(entry, int):
                ciphertext = entry
            else:
                ciphertext = entry.get("ciphertext")

            if ciphertext is None:
                continue

            calculated = hash_ciphertext(ciphertext)

            if calculated == receipt_input:
                found = True
                break

        if found:
            st.success("Receipt found. Your vote is present in the ledger.")
            append_log(f"Receipt matched: {receipt_input}")
        else:
            st.error("Receipt not found. The vote may not be recorded.")
            append_log(f"Receipt not found: {receipt_input}")

st.markdown("---")


# Display All Stored Receipts (Demo Mode)
with st.expander("Show All Encrypted Votes (Demo)"):

    votes = load_votes()
    rows = []

    for entry in votes:

        if isinstance(entry, int):
            ciphertext = entry
            timestamp = "N/A"
        elif isinstance(entry, dict):
            ciphertext = entry.get("ciphertext")
            timestamp = entry.get("timestamp", "N/A")
        else:
            continue

        if ciphertext is None:
            continue

        rows.append({
            "Ciphertext": str(ciphertext),
            "Receipt Hash": hash_ciphertext(ciphertext),
            "Timestamp": timestamp
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True)
