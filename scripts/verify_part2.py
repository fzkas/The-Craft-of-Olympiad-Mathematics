"""Gate 1 Symbolic & Computational Verification for Part II (Chapters 3–6)."""
import math
import sympy as sp

def vp(p, n):
    assert n != 0
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def verify_ch03():
    # Exmp 3.1 (IMO 1959/1)
    for n in range(1, 200):
        assert math.gcd(21*n + 4, 14*n + 3) == 1
    # Exmp 3.2: gcd(a^m - 1, a^n - 1) = a^gcd(m, n) - 1
    for a in [2, 3, 5]:
        for m in range(1, 10):
            for n in range(1, 10):
                assert math.gcd(a**m - 1, a**n - 1) == a**math.gcd(m, n) - 1
    # Ex 3.2: gcd(2028, 1287) = 39 = 7*2028 - 11*1287
    assert math.gcd(2028, 1287) == 39
    assert 7*2028 - 11*1287 == 39
    # Ex 3.3
    for n in range(-50, 51):
        assert math.gcd(5*n + 3, 7*n + 4) == 1
    # Ex 3.4: tau(360) = 24, sigma(360) = 1170
    assert sp.divisor_count(360) == 24
    assert sp.divisor_sigma(360, 1) == 1170
    # Ex 3.8: gcd(n^2+3, (n+1)^2+3) in {1, 13}
    vals = set(math.gcd(n*n + 3, (n+1)**2 + 3) for n in range(1, 200))
    assert vals == {1, 13}
    # Ex 3.11: 2^11 - 1 = 23 * 89
    assert 2**11 - 1 == 23 * 89
    # Ex 3.12: gcd(a^m + 1, a^n - 1)
    for a in [2, 3, 4, 5]:
        for m in range(1, 10):
            for n in range(1, 10):
                d = math.gcd(m, n)
                expected = (a**d + 1) if (n // d) % 2 == 0 else math.gcd(2, a - 1)
                assert math.gcd(a**m + 1, a**n - 1) == expected, f"fail {a},{m},{n}"
    # Ex 3.15: infinite family
    for k in range(2, 10):
        m = 2**k - 2
        n = 2**k * m
        assert set(sp.primefactors(m)) == set(sp.primefactors(n))
        assert set(sp.primefactors(m + 1)) == set(sp.primefactors(n + 1))
    print("Chapter 3 verified!")

def verify_ch04():
    assert pow(7, 2026, 100) == 49
    assert (7 * 11) % 19 == 1 and (7 * 17) % 19 == 5
    assert sp.totient(1000) == 400 and pow(3, 4001, 10) == 3
    # Ex 4.4 CRT
    assert 23 % 3 == 2 and 23 % 5 == 3 and 23 % 7 == 2
    # Ex 4.6
    for n in range(-20, 21):
        assert (n**5 - n) % 30 == 0
    # Ex 4.7 Wilson corollaries
    for p in [3, 5, 7, 11, 13, 17, 19]:
        assert math.factorial(p - 2) % p == 1
        assert math.factorial(p - 3) % p == (p - 1) // 2
    # Ex 4.8 non-coprime CRT
    assert 28 % 6 == 4 and 28 % 15 == 13
    # Ex 4.9 orders
    assert sp.n_order(2, 13) == 12
    assert sp.n_order(2, 17) == 8
    # Exmp 4.1: ((p-1)/2)!^2 == -1 mod p for p = 1 mod 4
    for p in [5, 13, 17, 29, 37, 41]:
        m = (p - 1) // 2
        assert (math.factorial(m)**2) % p == p - 1
    # Exmp 4.2: 2730 | a^13 - a
    for a in range(-20, 21):
        assert (a**13 - a) % 2730 == 0
    # Ex 4.15: sum_{a=1}^{p-1} a^k mod p
    for p in [5, 7, 11, 13]:
        for k in range(1, 20):
            s = sum(pow(a, k, p) for a in range(1, p)) % p
            exp = (p - 1) if k % (p - 1) == 0 else 0
            assert s == exp
    # Ex 4.16: Wolstenholme's theorem for primes 5 <= p <= 31
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        h = sum(sp.Rational(1, j) for j in range(1, p))
        assert h.p % (p * p) == 0
    print("Chapter 4 verified!")

def verify_ch05():
    assert vp(2, math.factorial(100)) == 97
    assert vp(5, math.factorial(100)) == 24
    assert vp(3, 2**18 - 1) == 3
    assert vp(2, 5**12 - 1) == 4
    # Exmp 5.2: v_2(C(2n,n)) = s_2(n)
    for n in range(1, 40):
        assert vp(2, math.comb(2*n, n)) == bin(n).count('1')
    # Exmp 5.3: 2^n | (3^n - 1)
    assert [n for n in range(1, 120) if (3**n - 1) % (2**n) == 0] == [1, 2, 4]
    # Exmp 5.4: 2026 = 2 * 1013 = 45^2 + 1^2
    assert sp.isprime(1013) and 2026 == 45**2 + 1**2 and 2028 == 2**2 * 3 * 13**2
    # Ex 5.5
    assert 45 == 6**2 + 3**2 and 50 == 7**2 + 1**2 and 65 == 8**2 + 1**2 and 98 == 7**2 + 7**2
    assert all(any(vp(p, n) % 2 == 1 for p in sp.primefactors(n) if p % 4 == 3) for n in [54, 99, 21])
    # Ex 5.8: v_p((p+1)^{p^n} - 1) = n + 1
    for p in [3, 5, 7]:
        for n in range(1, 4):
            assert vp(p, (p + 1)**(p**n) - 1) == n + 1
    # Ex 5.9: 2^{n-1} | (5^n - 1)
    assert [n for n in range(1, 120) if (5**n - 1) % (2**(n-1)) == 0] == [1, 2, 3, 4]
    # Ex 5.11: Legendre symbols
    assert sp.legendre_symbol(7, 19) == 1
    assert sp.legendre_symbol(15, 37) == -1
    for p in sp.primerange(5, 100):
        assert (sp.legendre_symbol(3, p) == 1) == (p % 12 in (1, 11))
        assert (sp.legendre_symbol(-3, p) == 1) == (p % 3 == 1)
        assert (sp.legendre_symbol(-2, p) == 1) == (p % 8 in (1, 3))
    # Ex 5.15: a^p + b^p = p^c with gcd(a,b)=1
    sols15 = []
    for p in [3, 5, 7]:
        for a in range(1, 15):
            for b in range(1, 15):
                if math.gcd(a, b) != 1:
                    continue
                val = a**p + b**p
                c = 0
                t = val
                while t % p == 0:
                    t //= p
                    c += 1
                if t == 1 and c >= 1:
                    sols15.append((a, b, c, p))
    assert set(sols15) == {(2, 1, 2, 3), (1, 2, 2, 3)}
    # Ex 5.16 (IMO 1990/3)
    assert [n for n in range(2, 300) if (2**n + 1) % (n*n) == 0] == [3]
    print("Chapter 5 verified!")

def verify_ch06():
    # Ex 6.1: xy - 3x + 2y = 11
    s1 = {(x, y) for x in range(-20, 21) for y in range(-20, 21) if x*y - 3*x + 2*y == 11}
    assert s1 == {(-1, 8), (3, 4), (-3, -2), (-7, 2)}
    # Ex 6.2: 7x + 11y = 100 in N^2
    s2 = {(x, y) for x in range(1, 20) for y in range(1, 20) if 7*x + 11*y == 100}
    assert s2 == {(8, 4)}
    # Ex 6.3: 1/x + 1/y = 1/6 in N^2
    s3 = {(x, y) for x in range(1, 60) for y in range(1, 60) if 6*(x + y) == x*y}
    assert len(s3) == 9
    # Ex 6.5: n^2 + 5n + 1 = y^2
    assert [n for n in range(-40, 41) if n*n+5*n+1 >= 0 and math.isqrt(n*n+5*n+1)**2 == n*n+5*n+1] == [-8, -5, 0, 3]
    # Ex 6.6: PPTs with c < 30
    ppts = {(a, b, c) for c in range(1, 30) for b in range(1, c) for a in range(1, b)
            if a*a + b*b == c*c and math.gcd(math.gcd(a, b), c) == 1}
    assert ppts == {(3,4,5), (5,12,13), (8,15,17), (7,24,25), (20,21,29)}
    # Ex 6.7: 3^x - 2^y = 1
    assert [(x, y) for x in range(20) for y in range(32) if 3**x - 2**y == 1] == [(1, 1), (2, 3)]
    # Ex 6.13: 3^x + 4^y = 5^z in N^3
    s13 = [(x, y, z) for x in range(1, 15) for y in range(1, 12) for z in range(1, 12) if 3**x + 4**y == 5**z]
    assert s13 == [(2, 2, 2)]
    # Ex 6.15: 2^x + 3^y = z^2 in N^3
    s15 = [(x, y, math.isqrt(2**x + 3**y)) for x in range(1, 20) for y in range(1, 14)
           if math.isqrt(2**x + 3**y)**2 == 2**x + 3**y]
    assert s15 == [(4, 2, 5)]
    # Vieta figure check: a^2 - 4ab + b^2 = 4
    for a, b in [(30, 8), (2, 8), (8, 2), (0, 2)]:
        assert a*a - 4*a*b + b*b == 4
    print("Chapter 6 verified!")

if __name__ == "__main__":
    verify_ch03()
    verify_ch04()
    verify_ch05()
    verify_ch06()
    print("ALL Part II (Chapters 3-6) assertions passed!")
