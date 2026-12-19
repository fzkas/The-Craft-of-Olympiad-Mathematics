"""Gate 1 Symbolic & Computational Verification for Part I (Chapters 1 & 2)."""
import math
import random
import sympy as sp

def verify_ch01():
    # Exmp 1.1: 3 | (a^2 + b^2) => 3 | a and 3 | b
    for a in range(-10, 11):
        for b in range(-10, 11):
            if (a*a + b*b) % 3 == 0:
                assert a % 3 == 0 and b % 3 == 0

    # Exmp 1.3: sum_{j=1}^n 1/j^2 <= 2 - 1/n
    s = sp.Rational(0)
    for n in range(1, 30):
        s += sp.Rational(1, n*n)
        assert s <= 2 - sp.Rational(1, n)

    # Exmp 1.4: 4^n - 1 divisible by 3
    for n in range(1, 15):
        assert (4**n - 1) % 3 == 0

    # Exmp 1.5: x^3 + 2y^3 + 4z^3 = 0 has no nonzero solutions in [-15, 15]^3
    for x in range(-12, 13):
        for y in range(-12, 13):
            for z in range(-12, 13):
                if x**3 + 2*y**3 + 4*z**3 == 0:
                    assert (x, y, z) == (0, 0, 0)

    # Ex 1.1: odd n => 8 | (n^2 - 1)
    k = sp.Symbol('k', integer=True)
    assert sp.simplify((2*k + 1)**2 - 1 - 4*k*(k + 1)) == 0

    # Ex 1.5: sum j^3 = (n(n+1)/2)^2
    n = sp.Symbol('n', integer=True, positive=True)
    assert sp.simplify(((k*(k+1))/2)**2 + (k+1)**3 - ((k+1)*(k+2)/2)**2) == 0

    # Ex 1.6: every n in [12, 100] = 4a + 5b, a,b >= 0
    for m in range(12, 101):
        assert any((m - 5*b) >= 0 and (m - 5*b) % 4 == 0 for b in range(m//5 + 1))

    # Ex 1.7: 6 | (n^3 + 5n)
    assert sp.simplify((k+1)**3 + 5*(k+1) - (k**3 + 5*k) - (3*k*(k+1) + 6)) == 0
    assert sp.simplify(n**3 + 5*n - ((n-1)*n*(n+1) + 6*n)) == 0

    # Ex 1.8: prod (2j-1)/(2j) <= 1/sqrt(3n+1) < 1/sqrt(3n)
    assert sp.simplify((2*k+2)**2*(3*k+1) - (2*k+1)**2*(3*k+4)) == k
    p = sp.Rational(1)
    for m in range(1, 25):
        p *= sp.Rational(2*m - 1, 2*m)
        assert p**2 <= sp.Rational(1, 3*m + 1)
        assert p**2 < sp.Rational(1, 3*m)

    # Ex 1.10: Zeckendorf representation for 1..200
    fibs = [1, 2]
    while fibs[-1] <= 300:
        fibs.append(fibs[-1] + fibs[-2])
    def zeck(val):
        chosen = []
        rem = val
        idx = len(fibs) - 1
        while rem > 0:
            while fibs[idx] > rem:
                idx -= 1
            chosen.append(idx)
            rem -= fibs[idx]
            idx -= 2
        return chosen
    for val in range(1, 201):
        ch = zeck(val)
        assert sum(fibs[i] for i in ch) == val
        assert all(ch[i] - ch[i+1] >= 2 for i in range(len(ch) - 1))

    # Ex 1.12: x^2 + y^2 + z^2 = 2xyz only (0,0,0) in [-15, 15]^3
    for x in range(-15, 16):
        for y in range(-15, 16):
            for z in range(-15, 16):
                if x*x + y*y + z*z == 2*x*y*z:
                    assert (x, y, z) == (0, 0, 0)

    # Ex 1.14: every 1 <= k <= n! is sum of <= n distinct divisors of n! (n=1..5)
    def div_decomp(val, m):
        if m == 1:
            assert val == 1
            return [1]
        q, r = divmod(val, m)
        if q == 0:
            return [r]
        ds = [m * d for d in div_decomp(q, m - 1)]
        if r > 0:
            ds.append(r)
        return ds
    for m in range(1, 6):
        nf = math.factorial(m)
        for val in range(1, nf + 1):
            ds = div_decomp(val, m)
            assert sum(ds) == val
            assert len(ds) == len(set(ds)) <= m
            assert all(nf % d == 0 and d >= 1 for d in ds)

    print("Chapter 1 verified: all assertions passed!")

def verify_ch02():
    # Exmp 2.4: ab + a + b invariant
    a, b = sp.symbols('a b')
    assert sp.simplify((a*b + a + b + 1) - (a + 1)*(b + 1)) == 0
    for n in range(2, 7):
        # Test random merge orders
        for _ in range(10):
            arr = list(range(1, n + 1))
            while len(arr) > 1:
                random.shuffle(arr)
                x = arr.pop()
                y = arr.pop()
                arr.append(x*y + x + y)
            assert arr[0] == math.factorial(n + 1) - 1

    # Ex 2.4: 10x10 2x2-block coloring
    colors = [[((i // 2) + (j // 2)) % 2 for j in range(10)] for i in range(10)]
    black = sum(colors[i][j] == 0 for i in range(10) for j in range(10))
    white = sum(colors[i][j] == 1 for i in range(10) for j in range(10))
    assert (black, white) == (52, 48)
    for i in range(10):
        for j in range(7):
            assert sum(colors[i][j+t] == 0 for t in range(4)) == 2
            assert sum(colors[j+t][i] == 0 for t in range(4)) == 2

    # Ex 2.6: parity of sum 1..2025
    assert (2025 * 2026 // 2) % 2 == 1

    # Ex 2.10: HT -> TH inversion count decreases by exactly 1
    def inv_count(s):
        return sum(1 for i in range(len(s)) for j in range(i+1, len(s)) if s[i] == 'H' and s[j] == 'T')
    for _ in range(20):
        s = [random.choice(['H', 'T']) for _ in range(12)]
        I0 = inv_count(s)
        moves = 0
        while True:
            opts = [i for i in range(len(s)-1) if s[i] == 'H' and s[i+1] == 'T']
            if not opts:
                break
            i = random.choice(opts)
            prev = inv_count(s)
            s[i], s[i+1] = 'T', 'H'
            assert inv_count(s) == prev - 1
            moves += 1
        assert moves == I0 and inv_count(s) == 0

    # Ex 2.14 (IMO 1986/3): exact monovariant identity & simulation
    xs = list(sp.symbols('x1 x2 x3 x4 x5'))
    def f(v):
        return sum((v[i] - v[(i+2)%5])**2 for i in range(5))
    def move(v, idx):
        w = list(v)
        y = v[idx]
        w[(idx-1)%5] += y
        w[idx] = -y
        w[(idx+1)%5] += y
        return w
    S = sum(xs)
    for idx in range(5):
        assert sp.simplify(f(move(xs, idx)) - f(xs) - 2*xs[idx]*S) == 0
    # Simulate a few random positive-sum pentagons
    for _ in range(10):
        v = [random.randint(-8, 8) for _ in range(5)]
        if sum(v) <= 0:
            v[0] += 1 - sum(v)
        Sval = sum(v)
        while any(val < 0 for val in v):
            neg = [i for i, val in enumerate(v) if val < 0]
            i = random.choice(neg)
            f0 = f(v)
            y = v[i]
            v = move(v, i)
            assert sum(v) == Sval
            assert f(v) - f0 == 2 * y * Sval < 0

    print("Chapter 2 verified: all assertions passed!")

if __name__ == "__main__":
    random.seed(42)
    verify_ch01()
    verify_ch02()
