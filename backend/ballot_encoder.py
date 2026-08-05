"""
Ballot encoding utilities for the voting system.

Supports:
- Binary elections (yes/no)
- Multi-candidate elections using integer encoding
"""
def encode_yes_no(vote: str):
    vote = vote.lower().strip()
    return 1 if vote in ("yes", "y", "1") else 0


def decode_yes_no(total_yes: int, num_votes: int):
    yes = total_yes
    no = num_votes - yes
    percent = (yes / num_votes * 100) if num_votes > 0 else 0

    return {
        "yes": yes,
        "no": no,
        "percent_yes": round(percent, 2),
        "total": num_votes
    }


def auto_generate_names(n):
    return [f"Candidate {i+1}" for i in range(n)]


def encode_multi_candidate(choice_index: int, num_candidates: int):
    """
    Encodes selected candidate as integer 0..N-1.
    """
    if choice_index < 0 or choice_index >= num_candidates:
        raise ValueError("Invalid candidate index")

    return choice_index


def decode_candidate_results(decrypted_votes, candidate_names):
    """
    Given decrypted integer votes (0..N-1), construct a histogram.
    """
    results = {name: 0 for name in candidate_names}

    for v in decrypted_votes:
        idx = int(v)
        if 0 <= idx < len(candidate_names):
            results[candidate_names[idx]] += 1

    return results
