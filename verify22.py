"""Check that f below is a Boolean function on 22 variables with real degree 7 and sensitivity 22.

f(x1..x22) = g( K(x1..x6), K(x7..x12), NAE(x13,x14,x15), NAE(x16,x17,x18), x19, x20, x21, x22 )

K   = Kushilevitz's 6-bit function (degree 3)
NAE = not-all-equal on 3 bits (degree 2)
g   = the 8-bit function with truth table G: bit i of G is g(y1..y8) for i = y1 + 2*y2 + ... + 128*y8

The script builds all 2^22 values of f, computes the coefficients of its unique multilinear
polynomial with a Moebius transform in exact integer arithmetic, and reports the degree and the
number of single-bit flips of the all-zero input that change f.

Standard library only. Takes a few seconds.
"""
G = 0x11180530f35fe7778111a355c533e7778111c533a355e7778111035f053f777e
N_VARS = 22

TRIPLES = [(0, 2, 3), (0, 1, 4), (0, 3, 4), (1, 2, 3), (1, 2, 4),
           (0, 1, 5), (0, 2, 5), (1, 3, 5), (2, 4, 5), (3, 4, 5)]


def kushilevitz(z):
    pairs = sum(z[i] * z[j] for i in range(6) for j in range(i + 1, 6))
    return sum(z) - pairs + sum(z[a] * z[b] * z[c] for a, b, c in TRIPLES)


def nae(a, b, c):
    return 0 if a == b == c else 1


K_TABLE = [kushilevitz([(v >> i) & 1 for i in range(6)]) for v in range(64)]
assert set(K_TABLE) == {0, 1}
NAE_TABLE = [nae(v & 1, (v >> 1) & 1, (v >> 2) & 1) for v in range(8)]


def f(x):
    y = (K_TABLE[x & 63]
         | K_TABLE[(x >> 6) & 63] << 1
         | NAE_TABLE[(x >> 12) & 7] << 2
         | NAE_TABLE[(x >> 15) & 7] << 3
         | ((x >> 18) & 15) << 4)
    return (G >> y) & 1


def main():
    n = N_VARS
    table = [f(x) for x in range(1 << n)]
    sensitivity_at_zero = sum(table[1 << i] != table[0] for i in range(n))

    coeff = table[:]                       # Moebius transform, in place
    for i in range(n):
        step = 1 << i
        for start in range(0, 1 << n, 2 * step):
            lo = coeff[start:start + step]
            hi = coeff[start + step:start + 2 * step]
            coeff[start + step:start + 2 * step] = [h - l for h, l in zip(hi, lo)]
    degree = max(bin(s).count("1") for s, c in enumerate(coeff) if c)

    print("variables:", n)
    print("f(0):", table[0])
    print("sensitivity at 0:", sensitivity_at_zero)
    print("exact degree:", degree)
    ok = table[0] == 0 and sensitivity_at_zero == 22 and degree == 7
    print("VALID" if ok else "INVALID")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
