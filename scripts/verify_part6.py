#!/usr/bin/env python3
"""
scripts/verify_part6.py
Comprehensive verification for Phase 3F (Part VI + Appendices A-D):
1. Global exercise count = 330 across all chapters with exact difficulty totals
   {1: 50, 2: 82, 3: 99, 4: 66, 5: 33}.
2. Every exercise label has matching hint1/hint2/hint3 entries in hints/.
3. Exact symbolic / numerical verification of Part VI problems & Appendix B examples.
"""

import glob
import math
import random
import re
from collections import Counter
import sympy as sp

def check_exercise_inventory():
    ex_labels = []
    diffs = Counter()
    for path in sorted(glob.glob("chapters/*/*.tex")):
        txt = open(path).read()
        for m in re.finditer(r"\\exitem\{(\d)\}\{([^}]+)\}", txt):
            d, lbl = int(m.group(1)), m.group(2)
            diffs[d] += 1
            ex_labels.append(lbl)
    assert len(ex_labels) == 330, f"Expected 330 exercises, got {len(ex_labels)}"
    assert len(ex_labels) == len(set(ex_labels)), "Duplicate exercise labels found!"
    expected = {1: 50, 2: 82, 3: 99, 4: 66, 5: 33}
    got = {k: diffs[k] for k in range(1, 6)}
    assert got == expected, f"Difficulty mismatch: got {got}, expected {expected}"

    hint_sets = {1: set(), 2: set(), 3: set()}
    for path in sorted(glob.glob("hints/*.tex")):
        txt = open(path).read()
        for m in re.finditer(r"\\hintentry\{(\d)\}\{([^}]+)\}", txt):
            t, lbl = int(m.group(1)), m.group(2)
            hint_sets[t].add(lbl)
    ex_set = set(ex_labels)
    for t in (1, 2, 3):
        missing = sorted(ex_set - hint_sets[t])
        extra = sorted(hint_sets[t] - ex_set)
        assert not missing, f"Missing Tier {t} hints: {missing}"
        assert not extra, f"Extra Tier {t} hints: {extra}"
    print(f"[OK] Inventory: 330/330 exercises, diffs={got}, all 3 hint tiers complete.")

def verify_set_a():
    # mix-01: n >= 1, (n+2) | (n^2+10)
    sols = [n for n in range(1, 200) if (n*n + 10) % (n + 2) == 0]
    assert sols == [5, 12], sols
    # mix-02: (a+b)(b+c)(c+a) >= 8 for abc=1
    rng = random.Random(2026)
    for _ in range(2000):
        a = math.exp(rng.uniform(-2, 2))
        b = math.exp(rng.uniform(-2, 2))
        c = 1.0 / (a * b)
        assert (a+b)*(b+c)*(c+a) >= 8.0 - 1e-12
    # mix-03: 4-digit strictly increasing
    cnt = sum(1 for x in range(1000, 10000) if list(str(x)) == sorted(set(str(x))))
    assert cnt == math.comb(9, 4) == 126
    # mix-04: 9-12-15 triangle
    assert 9**2 + 12**2 == 15**2
    assert 15 / 2 == 7.5 and (9 * 12) / 15 == 7.2
    # mix-05: xy - 3x - 2y = 5 -> (x-2)(y-3) = 11
    pairs = sorted((x, y) for x in range(-50, 51) for y in range(-50, 51) if x*y - 3*x - 2*y == 5)
    assert pairs == [(-9, 2), (1, -8), (3, 14), (13, 4)], pairs
    # mix-07: P(x) = 2x^2 + x + 1
    x = sp.Symbol("x")
    P = 2*x**2 + x + 1
    assert [P.subs(x, k) for k in (0, 1, 2)] == [1, 4, 11]
    assert all((2*n*n + n + 1) % 3 != 0 for n in range(3))
    # mix-08: trapezoid harmonic mean of 10 and 6
    assert abs(2*10*6/(10+6) - 7.5) < 1e-12
    # mix-09: 7x7 minus corners mod 3
    counts = [0, 0, 0]
    for r in range(7):
        for c in range(7):
            if (r, c) in {(0, 0), (0, 6), (6, 0), (6, 6)}:
                continue
            counts[(r + c) % 3] += 1
    assert counts == [13, 16, 16], counts
    # mix-10: last two digits of 7^2026
    assert pow(7, 2026, 100) == 49
    print("[OK] Set A (mix-01..mix-10) verified.")

def verify_set_b():
    # mix-12: Fact 5, BC=12, IM=10 -> MD=8
    assert math.sqrt(10**2 - 6**2) == 8.0
    # mix-13(a): consecutive composites for n=1..12
    for n in range(1, 13):
        base = math.factorial(n + 1)
        assert all(not sp.isprime(base + j) for j in range(2, n + 2))
    # mix-14: sum a/(b^2+1) >= 3/2 for a,b,c>0, a+b+c=3
    rng = random.Random(2027)
    for _ in range(3000):
        u, v, w = [rng.uniform(0.01, 3.0) for _ in range(3)]
        s = u + v + w
        a, b, c = 3*u/s, 3*v/s, 3*w/s
        val = a/(b*b + 1) + b/(c*c + 1) + c/(a*a + 1)
        assert val >= 1.5 - 1e-12, (a, b, c, val)
    # mix-18: frog jumps 1..n -> reachable iff n % 4 in (0, 3)
    for n in range(1, 14):
        dp = {0}
        for k in range(1, n + 1):
            dp = {p + k for p in dp} | {p - k for p in dp}
        assert (0 in dp) == (n % 4 in (0, 3)), f"mix-18 fail at n={n}"
    # mix-19: sum C(n, 3k) = (2^n + 2 cos(n pi/3))/3, S(12) = 1366
    for n in range(0, 21):
        exact = sum(math.comb(n, 3*k) for k in range(n // 3 + 1))
        formula = (2**n + 2*math.cos(n * math.pi / 3)) / 3
        assert abs(exact - formula) < 1e-9, f"mix-19 fail at n={n}"
    assert sum(math.comb(12, 3*k) for k in range(5)) == 1366
    # mix-16 & mix-20: geometry checks
    O1, r1, O2, r2 = (-1.2, 0.0), 2.1, (1.6, 0.0), 1.5
    d = O2[0] - O1[0]
    ax = (r1*r1 - r2*r2 + d*d) / (2*d)
    ay = math.sqrt(r1*r1 - ax*ax)
    A, B = (O1[0]+ax, ay), (O1[0]+ax, -ay)
    cos_t = (r1 - r2) / d
    sin_t = math.sqrt(1 - cos_t*cos_t)
    C, D = (O1[0]+r1*cos_t, r1*sin_t), (O2[0]+r2*cos_t, r2*sin_t)
    t_mid = (A[0] - C[0]) / (D[0] - C[0])
    assert abs(t_mid - 0.5) < 1e-12
    print("[OK] Set B (mix-11..mix-20) verified.")

def verify_set_c():
    # mix-21: n | 2^n - 1 for n=1..5000
    assert [n for n in range(1, 5001) if (pow(2, n, n) - 1) % n == 0] == [1]
    # mix-25: IMO 1995/2 across 5000 random trials + (1,1,1)
    rng = random.Random(1995)
    for _ in range(5000):
        a = math.exp(rng.uniform(-2.5, 2.5))
        b = math.exp(rng.uniform(-2.5, 2.5))
        c = 1.0 / (a * b)
        val = 1/(a**3*(b+c)) + 1/(b**3*(c+a)) + 1/(c**3*(a+b))
        assert val >= 1.5 - 1e-11, (a, b, c, val)
    # mix-26: (a^2 + b^2 + 1)/(ab) = k -> k=3, odd Fibonacci pairs
    fib = [0, 1, 1]
    for _ in range(25):
        fib.append(fib[-1] + fib[-2])
    found = set()
    for a in range(1, 1500):
        for b in range(a, 1500):
            num = a*a + b*b + 1
            if num % (a*b) == 0:
                k = num // (a*b)
                assert k == 3, f"Found k={k} at {(a, b)}"
                found.add((a, b))
    odd_fib_pairs = {(1, 1)} | {(fib[2*m-1], fib[2*m+1]) for m in range(1, 10) if fib[2*m+1] < 1500}
    assert found == odd_fib_pairs, f"Mismatch: {found ^ odd_fib_pairs}"
    # mix-30: Euler's four-square identity symbolically
    a1, a2, a3, a4, b1, b2, b3, b4 = sp.symbols("a1 a2 a3 a4 b1 b2 b3 b4")
    c1 = a1*b1 - a2*b2 - a3*b3 - a4*b4
    c2 = a1*b2 + a2*b1 + a3*b4 - a4*b3
    c3 = a1*b3 - a2*b4 + a3*b1 + a4*b2
    c4 = a1*b4 + a2*b3 - a3*b2 + a4*b1
    lhs = (a1**2 + a2**2 + a3**2 + a4**2) * (b1**2 + b2**2 + b3**2 + b4**2)
    rhs = c1**2 + c2**2 + c3**2 + c4**2
    assert sp.expand(lhs - rhs) == 0
    print("[OK] Set C (mix-21..mix-30) verified (incl. Euler 4-square identity).")

def verify_appendix_b():
    # exmp:app-b-tangent: (x+2)/9 - x/(x^2+2) == (x-1)^2 (x+4) / (9(x^2+2))
    x = sp.Symbol("x")
    f = x / (x**2 + 2)
    assert sp.simplify(sp.diff(f, x).subs(x, 1) - sp.Rational(1, 9)) == 0
    diff_expr = sp.together((x + 2)/9 - f)
    target = (x - 1)**2 * (x + 4) / (9 * (x**2 + 2))
    assert sp.simplify(diff_expr - target) == 0
    # exmp:app-b-lagrange: max x^2 y on x+y=3, x,y>=0 is 4 at (2,1)
    y = 3 - x
    F = x**2 * y
    crits = [r for r in sp.solve(sp.diff(F, x), x) if 0 <= r <= 3]
    vals = [F.subs(x, v) for v in [0, 3] + crits]
    assert max(vals) == 4
    print("[OK] Appendix B calculus worked examples verified.")

if __name__ == "__main__":
    check_exercise_inventory()
    verify_set_a()
    verify_set_b()
    verify_set_c()
    verify_appendix_b()
    print("ALL PHASE 3F VERIFICATIONS PASSED!")
