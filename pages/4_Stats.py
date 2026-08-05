import streamlit as st
import pandas as pd
import altair as alt
import os

from backend.paillier_full import decrypt
from backend.database import load_votes, append_log
from backend.key_store import load_keys   # IMPORTANT: Load same keypair used for voting


# Page Configuration
st.set_page_config(
    page_title="Voting Statistics – AnonVote",
    layout="wide"
)


# Load Custom CSS
def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()
append_log("Statistics page opened")


# Load Paillier Keys (correct method)
PUB, PRIV = load_keys()   


# Main Title
st.title("Voting Statistics")
st.write("This page presents a simple statistical summary of the decrypted votes.")
st.markdown("---")


# Load encrypted votes
votes = load_votes()

if not votes:
    st.warning("No votes available.")
    append_log("Stats attempted but no votes found")
    st.stop()


# Decrypting Votes
st.subheader("Decrypted Votes")

raw_decrypted = []
normalized = []

for entry in votes:

    # Support integer (old) or dict w/ ciphertext
    if isinstance(entry, int):
        ciphertext = entry
    elif isinstance(entry, dict):
        ciphertext = entry.get("ciphertext")
        if ciphertext is None:
            append_log("Stats: malformed vote entry skipped")
            continue
    else:
        append_log("Stats: invalid vote entry skipped")
        continue

    # Decrypt
    try:
        value = decrypt(PRIV, ciphertext)
    except Exception as e:
        append_log(f"Decrypt error: {e}")
        continue

    # CORRECT NORMALIZATION (only count exact 1 as YES)
    vote_norm = 1 if value == 1 else 0

    raw_decrypted.append(value)
    normalized.append(vote_norm)


yes_count = sum(normalized)
no_count = len(normalized) - yes_count

append_log(f"Stats computed: yes={yes_count}, no={no_count}, total={len(normalized)}")


# Summary Box
st.write(f"Yes votes: {yes_count}")
st.write(f"No votes: {no_count}")
st.write(f"Total votes counted: {len(normalized)}")
st.markdown("---")


# Detailed Breakdown Table
st.subheader("Vote Breakdown")

safe_values = []
for val in raw_decrypted:
    if isinstance(val, int) and val > 10000:
        safe_values.append("(large encrypted output)")
    else:
        safe_values.append(val)

df = pd.DataFrame({
    "Decrypted Value": safe_values,
    "Normalized Vote (0 = No, 1 = Yes)": normalized
})

st.dataframe(df, use_container_width=True)
st.markdown("---")


# Bar Chart Visualization
st.subheader("Vote Distribution")

chart_df = pd.DataFrame({
    "Vote": ["No", "Yes"],
    "Count": [no_count, yes_count]
})

chart = (
    alt.Chart(chart_df)
    .mark_bar(size=70)
    .encode(
        x=alt.X("Vote:O", title="Vote"),
        y=alt.Y("Count:Q", title="Count"),
        color=alt.Color("Vote", scale=alt.Scale(range=["#d9534f", "#5cb85c"])),
        tooltip=["Vote", "Count"]
    )
    .properties(height=350)
)

st.altair_chart(chart, use_container_width=True)
