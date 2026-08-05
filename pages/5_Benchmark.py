import streamlit as st
import time
import pandas as pd
import altair as alt
import os
import random

from backend.paillier_full import generate_keys, encrypt, decrypt
from backend.mixnet import mix_shuffle
from backend.database import append_log


# Page Configuration
st.set_page_config(
    page_title="Benchmark – AnonVote",
    layout="wide"
)


# Load CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()
append_log("Benchmark page opened")


# Persistent Keys
if "KEYS" not in st.session_state:
    st.session_state.KEYS = generate_keys()

PUB, PRIV = st.session_state.KEYS



# Benchmark Configuration
st.title("Benchmark Configuration")

num_votes = st.slider(
    "Number of simulated votes:",
    min_value=5,
    max_value=300,
    value=30,
    step=5
)

run_benchmark = st.button("Run Benchmark", use_container_width=True)


# Run Benchmark
if run_benchmark:

    append_log(f"Benchmark started with {num_votes} votes")

    votes = [random.randint(0, 1) for _ in range(num_votes)]

    # Encryption phase
    start = time.time()
    try:
        encrypted = [encrypt(PUB, v) for v in votes]
        enc_time = time.time() - start
    except Exception as e:
        st.error(f"Encryption failed: {e}")
        append_log(f"Encryption error: {e}")
        st.stop()

    append_log(f"Encryption time: {enc_time:.4f}s")

    # Mixnet shuffle phase
    start = time.time()
    try:
        shuffled = mix_shuffle(encrypted, PUB)
        mix_time = time.time() - start
    except Exception as e:
        st.error(f"Mixnet shuffle failed: {e}")
        append_log(f"Mixnet error: {e}")
        st.stop()

    append_log(f"Mixnet time: {mix_time:.4f}s")

    # Decryption phase
    start = time.time()
    try:
        decrypted = [decrypt(PRIV, c) for c in encrypted]
        dec_time = time.time() - start
    except Exception as e:
        st.error(f"Decryption failed: {e}")
        append_log(f"Decryption error: {e}")
        st.stop()

    append_log(f"Decryption time: {dec_time:.4f}s")


    # Benchmark Results
    st.subheader("Benchmark Results")

    results_df = pd.DataFrame({
        "Operation": ["Encrypt", "Mixnet Shuffle", "Decrypt"],
        "Time (seconds)": [enc_time, mix_time, dec_time],
        "Time per vote (ms)": [
            (enc_time / num_votes) * 1000,
            (mix_time / num_votes) * 1000,
            (dec_time / num_votes) * 1000
        ]
    })

    st.dataframe(results_df, use_container_width=True)

    # Visualization
    chart = (
        alt.Chart(results_df)
        .mark_bar()
        .encode(
            x="Operation",
            y="Time (seconds)",
            tooltip=["Operation", "Time (seconds)", "Time per vote (ms)"],
            color=alt.Color("Operation", scale=alt.Scale(scheme="tableau20"))
        )
        .properties(title="Execution Time Comparison", height=350)
    )

    st.altair_chart(chart, use_container_width=True)

    # Summary Explanation
    st.write(
        """
    Benchmark Summary:

    - Encryption time increases with number of votes.
    - Mixnet shuffle is usually the slowest step.
    - Decryption is fast due to small message size.
    - Per-vote timing helps estimate scalability.

    Your benchmark ran successfully.
    """
    )
