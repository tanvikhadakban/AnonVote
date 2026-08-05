import streamlit as st
import os

from backend.paillier_full import generate_keys, encrypt
from backend.ballot_encoder import (
    encode_yes_no,
    auto_generate_names,
    encode_multi_candidate
)
from backend.database import save_vote, append_log
from backend.utils import hash_ciphertext


from backend.key_store import load_keys  



# Page Configuration
st.set_page_config(
    page_title="Cast Vote – AnonVote",
    layout="wide"
)

# Load CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
load_css()

append_log("Opened Voting Page")



# Load keys once (ALWAYS USE SAME KEYPAIR)
PUB, PRIV = load_keys()     # <---- CORRECT
# DO NOT replace them with session keys



# Main UI
st.title("Cast Your Vote")
st.write("Select the election type and submit your vote below.")
st.markdown("---")

# Select election type
election_type = st.radio(
    "Select Election Type:",
    ["Yes / No", "Multi-Candidate"],
    horizontal=True
)

# YES / NO Election

if election_type == "Yes / No":
    st.subheader("Yes / No Election")

    vote_choice = st.radio(
        "Select your vote:",
        ["Yes", "No"],
        horizontal=True
    )

    if st.button("Submit Vote", use_container_width=True):

        try:
            encoded = encode_yes_no(vote_choice)
            ciphertext = encrypt(PUB, encoded)
            receipt = hash_ciphertext(ciphertext)

            save_vote(ciphertext)
            append_log(
                f"YES/NO vote → choice={vote_choice}, encoded={encoded}, ciphertext={ciphertext}"
            )

            st.success("Your encrypted vote has been recorded.")
            st.write(f"Receipt: {receipt}")

        except Exception as e:
            st.error("An error occurred while submitting your vote.")
            append_log(f"ERROR in YES/NO vote → {e}")



# MULTI-CANDIDATE Election
else:
    st.subheader("Multi-Candidate Election")

    count = st.number_input(
        "Number of candidates:",
        min_value=2,
        max_value=10,
        value=3,
        step=1
    )

    name_mode = st.radio(
        "Candidate Name Mode:",
        ["Auto-generate", "Enter manually"],
        horizontal=True
    )

    # Candidate names
    if name_mode == "Auto-generate":
        names = auto_generate_names(count)
    else:
        names = []
        for i in range(count):
            names.append(st.text_input(f"Candidate {i+1} name:", f"Candidate {i+1}"))

    choice_index = st.radio(
        "Vote For:",
        list(range(len(names))),
        format_func=lambda i: names[i]
    )

    if st.button("Submit Vote", use_container_width=True):

        try:
            encoded = encode_multi_candidate(choice_index, len(names))
            ciphertext = encrypt(PUB, encoded)
            receipt = hash_ciphertext(ciphertext)

            save_vote(ciphertext)
            append_log(
                f"MULTI vote → candidate={names[choice_index]}, encoded={encoded}, ciphertext={ciphertext}"
            )

            st.success("Your encrypted vote has been recorded.")
            st.write(f"Receipt: {receipt}")

        except Exception as e:
            st.error("An error occurred while submitting your vote.")
            append_log(f"ERROR in MULTI vote → {e}")
