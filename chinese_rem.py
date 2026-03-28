#!/usr/bin/env python3
"""chinese_rem - Chinese Remainder Theorem solver."""
import sys
def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x
def crt(remainders, moduli):
    if len(remainders) != len(moduli): raise ValueError("Length mismatch")
    M = 1
    for m in moduli: M *= m
    x = 0
    for r, m in zip(remainders, moduli):
        Mi = M // m
        _, inv, _ = extended_gcd(Mi, m)
        x += r * Mi * inv
    return x % M
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: chinese_rem r1,r2,r3 m1,m2,m3"); sys.exit(1)
    remainders = [int(x) for x in sys.argv[1].split(",")]
    moduli = [int(x) for x in sys.argv[2].split(",")]
    result = crt(remainders, moduli)
    for r, m in zip(remainders, moduli): print(f"  x ≡ {r} (mod {m})")
    print(f"  x = {result}")
