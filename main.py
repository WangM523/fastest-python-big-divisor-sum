"""Sum of divisors sigma(X) for up to 128 integers X < 2^62.

Trial division by the primes below 1000, a deterministic Miller-Rabin
test for 64-bit integers, perfect-square shortcut, and Pollard's rho
with Brent's cycle search (batched gcd, retrying with the next
polynomial constant when a cycle closes without a factor).
"""
import os
from math import gcd, isqrt


def small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(limit + 1) if sieve[i]]


PRIMES = small_primes()


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n has no small factor)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 1373653:
        bases = (2, 3)
    elif n < 9080191:
        bases = (31, 73)
    elif n < 4759123141:
        bases = (2, 7, 61)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    """A nontrivial factor of composite n, by Brent's Pollard rho."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                steps = 128 if r - k > 128 else r - k
                for _ in range(steps):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    """Sum of all positive divisors of n."""
    factors = {}
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
            if n == 1:
                break
    # What is left has no prime factor below 1000.
    stack = [(n, 1)] if n > 1 else []
    while stack:
        x, mult = stack.pop()
        root = isqrt(x)
        if root * root == x:
            stack.append((root, mult * 2))
        elif is_prime(x):
            factors[x] = factors.get(x, 0) + mult
        else:
            d = pollard(x)
            stack.append((d, mult))
            stack.append((x // d, mult))
    result = 1
    for p, e in factors.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    numbers = list(map(int, data[1:1 + int(data[0])])) if data else []
    cache = {}
    answers = []
    for x in numbers:
        if x not in cache:
            cache[x] = sigma(x)
        answers.append(str(cache[x]))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
