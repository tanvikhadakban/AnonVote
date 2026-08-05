import streamlit as st
import os

st.set_page_config(
    page_title="AnonVote – Secure E-Voting",
   
    layout="wide"
)

def load_css():
    css_path = os.path.join("static", "cyber.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.markdown("<h1 class='title'>AnonVote: Privacy-Preserving E-Voting System</h1>", unsafe_allow_html=True)
st.markdown("### Secure • Anonymous • Verifiable")
st.markdown("---")

st.subheader("Why AnonVote?")

st.write(
    """
Traditional online voting platforms often expose sensitive information such as:

- Voter identity
- Individual vote values
- Possibility of tally manipulation
- Limited ability for voters to verify inclusion

AnonVote addresses these problems by incorporating modern cryptographic tools:

- Paillier homomorphic encryption for encrypted tallying  
- Mixnet-style shuffling to break the link between voter and ciphertext  
- Receipt-based verification for voter confirmation  
- Full anonymity throughout the vote submission and tallying process  
"""
)

st.markdown("---")

st.subheader("Key Features")

st.write(
    """
- Implements the Paillier cryptosystem  
- Supports configurable Mixnet shuffling  
- Works with both binary and multi-candidate elections  
- Generates encrypted vote receipts  
- End-to-end encrypted → shuffled → tallied workflow  
- Integrated visualizations for understanding system behavior  
- Custom interface with a consistent dark theme  
"""
)

st.markdown("---")

st.subheader("How the System Is Used")

st.write(
    """
1. *Cast Vote*  
   Submit an encrypted vote through the voting module.

2. *Verify Vote*  
   Use a receipt to check that the encrypted vote is present.

4. *Statistics and Visualization*  
   Explore charts and intermediate steps involved in encryption and mixing.

5. *Logs*  
   Inspect recorded events such as encryption actions, verification attempts, and tally operations.
"""
)

st.markdown("---")

st.success("Use the sidebar to begin interacting with the system.")
