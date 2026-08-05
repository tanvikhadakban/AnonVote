# AnonVote — Privacy-Preserving Electronic Voting System

## Project Overview

AnonVote is an educational electronic voting system that demonstrates how privacy, anonymity, and verifiability can be achieved using modern cryptographic techniques. Every vote is encrypted, anonymized through a mixnet, and securely tallied without exposing individual ballots.

The project was developed to illustrate the practical application of homomorphic encryption and cryptographic protocols in secure electronic voting systems.

## Team

This project was developed as a **3-person team project**.

### My Contributions (Tanvi Khadakban)

- Implemented the **Paillier homomorphic encryption** and decryption logic
- Developed the **Mixnet module** for ballot shuffling and re-randomization
- Built the **Streamlit user interface** including:
  - Home page
  - Voting page
  - Verification page
  - Results dashboard
- Designed benchmarking and cryptography visualizations
- Created the step-by-step cryptographic pipeline walkthrough

### Other Team Contributions

Other team members developed the remaining backend components, including:

- Ballot encoding
- Vote database
- Key storage and management

## Features

- Privacy-preserving electronic voting
- Paillier Homomorphic Encryption
- Mixnet-based ballot anonymization
- Encrypted vote tallying
- Support for Yes/No and multi-candidate elections
- Vote receipt hashes for verification
- Audit logging
- Cryptographic performance benchmarking
- Interactive Streamlit dashboard

## Technologies Used

- Python
- Streamlit
- Pandas
- Altair
- JSON
- Paillier Homomorphic Encryption
- Mixnet Cryptography

## Project Structure

```text
AnonVote/
│── backend/
│── data/
│── pages/
│── static/
│── Screenshots/
│── Home.py
│── README.md
│── requirements.txt
│── .gitignore
└── AnonVote_demo-Recording.mp4
```

## Installation

Clone the repository:

```bash
git clone https://github.com/tanvikhadakban/AnonVote.git
```

Navigate to the project folder:

```bash
cd AnonVote
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run Home.py
```

## Screenshots

The repository contains screenshots demonstrating:

- Home Dashboard
- Voting Interface
- Vote Verification
- Election Results
- Cryptographic Benchmarking

All screenshots are available in the **Screenshots/** directory.

## Notes

This project was developed for **educational purposes** to demonstrate secure electronic voting concepts.

For simplicity:

- Smaller cryptographic key sizes are used.
- JSON files are used instead of a production database.
- The implementation is intended for learning and experimentation rather than production deployment.

## Future Improvements

- Deploy the application to the cloud
- Integrate a secure database (PostgreSQL/MongoDB)
- Add voter authentication
- Support distributed election authorities
- Implement threshold cryptography
- Improve scalability for large elections
