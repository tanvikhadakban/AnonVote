import random
from .paillier_full import rerandomize

def mix_shuffle(ciphertexts, pub):
    """Randomly shuffle and rerandomize ciphertexts."""
    shuffled = ciphertexts.copy()
    random.shuffle(shuffled)

    # Re-randomize each ciphertext
    output = [rerandomize(pub, c) for c in shuffled]
    return output
