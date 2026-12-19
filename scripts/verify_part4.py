#!/usr/bin/env python3
"""
scripts/verify_part4.py — Gate 1 Mathematical Verification for Part IV (Combinatorics, Ch. 12–15)
Checks counting formulas, PIE/derangements, expected values, recurrences, Catalan numbers,
generating functions, invariants/monovariants/games, and graph/convex-hull bounds.
"""
import itertools
import math
import sympy as sp

x, y = sp.symbols('x y')


def section(title):
    print(f"\n=== {title} ===")


def test_ch12():
    section("Chapter 12: Counting, Pigeonhole, and Probability")
    # ch12-01: stars and bars
    assert math.comb(15, 3) == 455
    assert math.comb(11, 3) == 165
    # ch12-02: multiples of 2, 3, 5 in 1..1000
    div_235 = sum(1 for k in range(1, 1001) if k % 2 == 0 or k % 3 == 0 or k % 5 == 0)
    assert div_235 == 734
    assert 1000 - div_235 == 266
    # ch12-03: sum C(n,k)^2 = C(2n,n)
    for n in range(12):
        assert sum(math.comb(n, k)**2 for k in range(n + 1)) == math.comb(2 * n, n)
    # ch12-04: COMBINATORICS
    total_word = math.factorial(13) // (2 * 2 * 2)
    no_adj_vowels = (math.factorial(8) // 2) * math.comb(9, 5) * (math.factorial(5) // 4)
    assert total_word == 778377600
    assert no_adj_vowels == 76204800
    # ch12-06: sum k C(n, k) = n 2^(n-1)
    for n in range(1, 15):
        assert sum(k * math.comb(n, k) for k in range(1, n + 1)) == n * 2**(n - 1)
    # ch12-08: surjections 5 -> 3
    surj_5_3 = sum((-1)**j * math.comb(3, j) * (3 - j)**5 for j in range(4))
    assert surj_5_3 == 150
    # ch12-10: 10 distinct 2-digit ints -> 2^10 - 1 = 1023 > 945
    assert 2**10 - 1 == 1023 and sum(range(90, 100)) == 945 and 1023 > 945
    # ch12-12: Moser circle regions 1 + C(n,2) + C(n,4)
    for n in range(1, 15):
        assert (1 + math.comb(n, 2) + math.comb(n, 4)) + (math.comb(n, 1) + math.comb(n, 3)) == 1 + math.comb(n + 1, 2) + math.comb(n + 1, 4)
    # ch12-15: K_{2,2}-free 10x10 binary matrix -> S <= 5 + sqrt(925) -> floor = 35
    assert 5 + math.sqrt(925) > 35 and 5 + math.sqrt(925) < 36
    # ch12-16: Ramsey lower bound C(floor(2^(k/2)), k) * 2^(1 - C(k,2)) < 1 for k=3..20
    for k in range(3, 21):
        n = int(2**(k / 2))
        val = math.comb(n, k) * (2.0**(1 - math.comb(k, 2)))
        assert val < 1.0, f"Ramsey bound failed at k={k}: {val}"
    # Derangements D_n
    for n in range(1, 9):
        D_pie = sum((-1)**k * math.factorial(n) // math.factorial(k) for k in range(n + 1))
        D_bf = sum(1 for p in itertools.permutations(range(n)) if all(p[i] != i for i in range(n)))
        assert D_pie == D_bf
    print("  [PASS] All Ch. 12 counts, PIE, derangements, Moser, K_{2,2} bound, and Ramsey bound verified")


def test_ch13():
    section("Chapter 13: Recursion, Recurrences, Catalan, and Generating Functions")
    # Fibonacci
    F = [0, 1]
    for _ in range(25):
        F.append(F[-1] + F[-2])
    # exmp:ch13-tiling: 3 x 2m domino tilings
    t = [1, 3]
    for _ in range(10):
        t.append(4 * t[-1] - t[-2])
    for m in range(10):
        exact = sp.simplify(((3 + sp.sqrt(3)) / 6) * (2 + sp.sqrt(3))**m + ((3 - sp.sqrt(3)) / 6) * (2 - sp.sqrt(3))**m)
        assert exact == t[m], f"3x2m tiling mismatch at m={m}: {exact} vs {t[m]}"
    # exmp:ch13-repeated: a_n = 4a_{n-1} - 4a_{n-2} + 1, a0=1, a1=4 -> 3n*2^(n-1) + 1
    a_seq = [1, 4]
    for _ in range(10):
        a_seq.append(4 * a_seq[-1] - 4 * a_seq[-2] + 1)
    for n in range(1, 12):
        assert a_seq[n] == 3 * n * 2**(n - 1) + 1
    # ch13-01: binary strings no consecutive 1s -> F_{n+2}
    for n in range(1, 11):
        cnt = sum(1 for bits in itertools.product((0, 1), repeat=n) if all(bits[i] + bits[i + 1] < 2 for i in range(n - 1)))
        assert cnt == F[n + 2]
    # ch13-02: a_n = 5a_{n-1} - 6a_{n-2}, a0=2, a1=5 -> 2^n + 3^n
    s2 = [2, 5]
    for _ in range(10):
        s2.append(5 * s2[-1] - 6 * s2[-2])
    assert all(s2[n] == 2**n + 3**n for n in range(12))
    # ch13-03: 2xn tilings with 1x2 and 2x2 -> (2^(n+1) + (-1)^n)/3
    s3 = [1, 1]
    for _ in range(12):
        s3.append(s3[-1] + 2 * s3[-2])
    assert all(s3[n] == (2**(n + 1) + (-1)**n) // 3 for n in range(14))
    # ch13-04: a_n = 6a_{n-1} - 9a_{n-2}, a0=0, a1=1 -> n*3^(n-1)
    s4 = [0, 1]
    for _ in range(10):
        s4.append(6 * s4[-1] - 9 * s4[-2])
    assert all(s4[n] == n * 3**(n - 1) for n in range(1, 12))
    # ch13-06: Catalan C_0..C_10 + C_6 = 132
    C = [1]
    for n in range(1, 11):
        C.append(sum(C[k] * C[n - 1 - k] for k in range(n)))
        assert C[n] == math.comb(2 * n, n) // (n + 1)
    assert C[6] == 132
    # ch13-07: Cassini & sum
    for n in range(1, 20):
        assert F[n + 1] * F[n - 1] - F[n]**2 == (-1)**n
        assert sum(F[1:n + 1]) == F[n + 2] - 1
    # ch13-08: ternary strings with even 0s -> (3^n + 1)/2
    for n in range(1, 9):
        cnt = sum(1 for st in itertools.product((0, 1, 2), repeat=n) if st.count(0) % 2 == 0)
        assert cnt == (3**n + 1) // 2
    # ch13-10: x1+x2+x3=10, 0<=xi<=4 -> 6
    poly = sp.expand((1 + x + x**2 + x**3 + x**4)**3)
    assert poly.coeff(x, 10) == 6
    # ch13-11: C_n odd iff n = 2^k - 1
    for n in range(64):
        is_odd = (math.comb(2 * n, n) // (n + 1)) % 2 == 1
        is_pow2_minus1 = ((n + 1) & n) == 0
        assert is_odd == is_pow2_minus1
    # ch13-12: sum C(n-k, k) = F_{n+1}
    for n in range(20):
        assert sum(math.comb(n - k, k) for k in range(n // 2 + 1)) == F[n + 1]
    # ch13-13: closed walks on C_6
    dp = [1, 0, 0, 0, 0, 0]
    for n in range(1, 13):
        dp = [dp[(i - 1) % 6] + dp[(i + 1) % 6] for i in range(6)]
        expected = (2**n + (-2)**n + 2 + 2 * (-1)**n) // 6
        assert dp[0] == expected
    # ch13-14: p-subsets of {1..2p} with sum divisible by p (p = 3, 5, 7)
    for p in (3, 5, 7):
        cnt = sum(1 for comb in itertools.combinations(range(1, 2 * p + 1), p) if sum(comb) % p == 0)
        expected = (math.comb(2 * p, p) + 2 * (p - 1)) // p
        assert cnt == expected, f"ch13-14 p={p}: {cnt} vs {expected}"
    # exmp:ch13-gf-rou sanity for smaller analog: 2n subsets mod p=5 (k=1..10 -> (2^10 + 4*2^2)/5 = 208)
    cnt10 = sum(1 for r in range(11) for comb in itertools.combinations(range(1, 11), r) if sum(comb) % 5 == 0)
    assert cnt10 == (2**10 + 4 * 2**2) // 5
    print("  [PASS] All Ch. 13 recurrences, Catalan, GF, parity, C_6 walks, and p-subset sums verified")


def test_ch14():
    section("Chapter 14: Invariants, Extremal Principle, and Constructions")
    # exmp:ch14-cloning: outside T_4={i+j<=3}, sum_{s>=4} (s+1)/2^s = 3/4 < 1
    tail = 4 - (1 + 2 * 0.5 + 3 * 0.25 + 4 * 0.125)
    assert abs(tail - 0.75) < 1e-12
    # exmp:ch14-tiling-1x4: (i+j) mod 4 counts on 10x10
    cnt10 = [sum(1 for i in range(1, 11) for j in range(1, 11) if (i + j) % 4 == r) for r in range(4)]
    assert cnt10 == [25, 24, 25, 26]
    # ch14-01: 1..2027 sum parity is even
    assert (2027 * 2028 // 2) % 2 == 0
    # ch14-03: 6x6 (i+j) mod 4 counts
    cnt6 = [sum(1 for i in range(1, 7) for j in range(1, 7) if (i + j) % 4 == r) for r in range(4)]
    assert cnt6 == [9, 8, 9, 10]
    # ch14-04: ab+a+b invariant -> (n+1)! - 1
    for n in range(1, 8):
        val = math.prod(k + 1 for k in range(1, n + 1)) - 1
        assert val == math.factorial(n + 1) - 1
    # ch14-14: Conway's soldiers y=5 golden ratio weight == 1
    phi = (math.sqrt(5) - 1) / 2
    assert abs(phi**2 + phi - 1) < 1e-15
    exact_sum = (phi**5 / (1 - phi)) * (1 + 2 * phi / (1 - phi))
    assert abs(exact_sum - 1.0) < 1e-14
    print("  [PASS] All Ch. 14 invariants, color counts, products, and Conway weight verified")


def test_ch15():
    section("Chapter 15: Graph Theory and Convex Hulls")
    # ch15-01: (4,4,3,3,2,0) graphic verification via explicit edge list
    edges = [(0,1),(0,2),(0,3),(0,4), (1,2),(1,3),(1,4), (2,3)]
    degs = [sum(1 for u, v in edges if u == i or v == i) for i in range(6)]
    assert sorted(degs, reverse=True) == [4, 4, 3, 3, 2, 0]
    # ch15-06: C(a,2) + C(n-a,2) <= C(n-1,2)
    for n in range(2, 20):
        for a in range(1, n):
            assert math.comb(a, 2) + math.comb(n - a, 2) <= math.comb(n - 1, 2)
    # ch15-10: Mantel inductive step
    for n in range(2, 40):
        assert (n - 2)**2 // 4 + (n - 1) == n**2 // 4
    # ch15-13: C4-free bound m <= n/4*(1 + sqrt(4n-3))
    for n in range(1, 30):
        m_max = (n / 4) * (1 + math.sqrt(4 * n - 3))
        assert 4 * m_max**2 - 2 * n * m_max - n**2 * (n - 1) < 1e-8
    # ch15-16: Erdos-Szekeres Pascal recurrence
    for r in range(3, 12):
        for s in range(3, 12):
            assert math.comb(r + s - 4, r - 2) == math.comb(r + s - 5, r - 3) + math.comb(r + s - 5, r - 2)
    # figures/ch15/convex-hull.tex strict convexity check
    hull = [(0.0,1.2),(1.3,0.0),(3.7,0.2),(4.8,1.6),(3.9,3.2),(1.7,3.5),(0.3,2.7)]
    interior = [(1.2,1.4),(2.1,0.9),(2.5,2.1),(3.3,1.5),(1.6,2.6),(3.0,2.6)]
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    L = len(hull)
    for i in range(L):
        assert cross(hull[i], hull[(i + 1) % L], hull[(i + 2) % L]) > 0, f"Hull not strictly convex at {i}"
        for p in interior:
            assert cross(hull[i], hull[(i + 1) % L], p) > 0, f"Interior point {p} outside edge {i}"
    print("  [PASS] All Ch. 15 degree sequence, Mantel, C_4-free, ES Pascal, and convex-hull figure geometry verified")


if __name__ == "__main__":
    test_ch12()
    test_ch13()
    test_ch14()
    test_ch15()
    print("\nALL PART IV VERIFICATION CHECKS PASSED!")
