import random
import math


# Utilities

def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

def L(x, n):
    return (x - 1) // n

# Miller–Rabin primality test
def is_prime(n, k=8):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2

    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False

    return True


def get_prime(bits):
    while True:
        p = random.getrandbits(bits)
        if p % 2 == 0:
            continue
        if is_prime(p):
            return p


# Key Generation

def generate_keys(bits=256):
    p = get_prime(bits // 2)
    q = get_prime(bits // 2)

    n = p * q
    g = n + 1

    lam = lcm(p - 1, q - 1)
    mu = pow(L(pow(g, lam, n * n), n), -1, n)

    pub = (n, g)
    priv = (lam, mu, n)

    return pub, priv

# Encryption

def encrypt(pub, m):
    n, g = pub
    r = random.randrange(1, n)
    nn = n * n
    return (pow(g, m, nn) * pow(r, n, nn)) % nn


def rerandomize(pub, c):
    n, g = pub
    nn = n * n
    r = random.randrange(1, n)
    return (c * pow(r, n, nn)) % nn


# Decryption (correct Paillier)

def decrypt(priv, c):
    lam, mu, n = priv
    nn = n * n

    x = pow(c, lam, nn)
    Lx = L(x, n)
    return (Lx * mu) % n
