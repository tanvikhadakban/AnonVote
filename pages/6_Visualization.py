import streamlit as st
import os
import random

from backend.paillier_full import generate_keys, encrypt, decrypt
from backend.mixnet import mix_shuffle
from backend.database import append_log

# Page Configuration
st.set_page_config(
    page_title="Cryptography Visualization – AnonVote",
    layout="wide"
)

# Load CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()
append_log("Visualization page opened")

# Persistent Keys
if "KEYS" not in st.session_state:
    st.session_state.KEYS = generate_keys()

PUB, PRIV = st.session_state.KEYS


# Main Title
st.title("Visualization")
st.write("This page explains how a vote is encrypted, anonymized, and decrypted in the system.")
st.markdown("---")


# Step 1: Choose a Vote
st.subheader("Step 1: Choose a Vote")

vote_val = st.radio(
    "Select a vote value:",
    [0, 1],
    format_func=lambda x: f"Vote {x} (No/Yes)"
)

append_log(f"Visualization selected vote = {vote_val}")


# Step 2: Encryption

st.subheader("Step 2: Paillier Encryption")

if st.button("Encrypt Vote", use_container_width=True):
    ciphertext = encrypt(PUB, vote_val)
    st.session_state["cipher"] = ciphertext

    append_log(f"Encrypted vote {vote_val} to ciphertext {ciphertext}")

    st.write("Ciphertext:")
    st.code(ciphertext, language="plaintext")

    st.write(
        """
Explanation:

Paillier encryption computes  
c = g^m * r^n mod n²

where  
m = the vote  
r = a new random value for each encryption  

This makes ciphertexts look different even if the same vote is encrypted twice.
        """
    )


# Step 3: Mixnet Shuffle
st.subheader("Step 3: Mixnet Shuffle")

if "cipher" in st.session_state:
    if st.button("Run Mixnet Shuffle", use_container_width=True):

        original_list = [
            st.session_state["cipher"],
            *[encrypt(PUB, random.randint(0, 1)) for _ in range(4)]
        ]

        shuffled = mix_shuffle(original_list, PUB)

        append_log("Mixnet shuffle executed")

        st.write("Before Shuffle:")
        st.code(original_list, language="plaintext")

        st.write("After Shuffle:")
        st.code(shuffled, language="plaintext")

        st.info(
            """
Explanation:

The Mixnet removes any link between the voter and their ciphertext by  
(1) shuffling the list of encrypted votes and  
(2) re-randomizing each ciphertext.  

This provides anonymity even if the original ordering was known.
            """
        )



# Step 4: Decryption
st.subheader("Step 4: Decryption")

if "cipher" in st.session_state:
    if st.button("Decrypt Vote", use_container_width=True):
        plaintext = decrypt(PRIV, st.session_state["cipher"])

        append_log(f"Decrypted ciphertext to {plaintext}")

        st.write(f"Decrypted value: {plaintext}")

        st.info(
            """
Explanation:

Paillier decryption extracts the vote m using the private key components.
Only the holder of the private key can recover the original vote.
            """
        )


# Completion Message
st.markdown("---")
st.write("Visualization complete. The steps above demonstrate how encryption, anonymization, and decryption work in the voting system.")
