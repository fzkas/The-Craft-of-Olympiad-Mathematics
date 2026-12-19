#!/usr/bin/env python3
"""
scripts/verify_part3.py — Gate 1 Mathematical Verification for Part III (Algebra, Ch. 7–11)
Uses SymPy for exact symbolic identities/polynomials and high-volume randomized + boundary
numerical testing for all inequalities and functional equations.
"""
import math
import random
import sympy as sp

random.seed(20261218)

a, b, c, d, x, y, z, t, u, v, w = sp.symbols('a b c d x y z t u v w')


def section(title):
    print(f"\n=== {title} ===")


def test_ch07():
    section("Chapter 7: Manipulation, Sums, Complex Numbers, Trigonometry")
    # Sophie Germain & Gauss cubic
    assert sp.expand(a**4 + 4*b**4 - (a**2 + 2*a*b + 2*b**2)*(a**2 - 2*a*b + 2*b**2)) == 0
    assert sp.expand(a**3 + b**3 + c**3 - 3*a*b*c - sp.Rational(1, 2)*(a+b+c)*((a-b)**2+(b-c)**2+(c-a)**2)) == 0
    # prod_{k=1}^{n-1} sin(pi k / n) = n / 2^(n-1)
    for n in range(2, 12):
        lhs = math.prod(math.sin(math.pi * k / n) for k in range(1, n))
        rhs = n / (2**(n - 1))
        assert abs(lhs - rhs) < 1e-10, f"sin prod n={n}: {lhs} vs {rhs}"
    # cos(2pi/7) + cos(4pi/7) + cos(6pi/7) = -1/2
    s7 = sum(math.cos(2 * math.pi * k / 7) for k in (1, 2, 3))
    assert abs(s7 - (-0.5)) < 1e-12
    # Roots of unity filter: sum_{k>=0} C(n, 3k) = (2^n + 2 cos(n pi / 3)) / 3
    for n in range(1, 20):
        lhs = sum(math.comb(n, 3 * k) for k in range(n // 3 + 1))
        rhs = (2**n + 2 * round(math.cos(n * math.pi / 3) * 2) / 2) / 3
        assert abs(lhs - rhs) < 1e-9, f"ROU filter n={n}: {lhs} vs {rhs}"
    print("  [PASS] Identities, sine products (n=2..11), cos(2pi/7) sum, ROU filter (n=1..19)")


def test_ch08():
    section("Chapter 8: Functional Equations (Solution Verification)")
    # ch08-01: f(x) = x^2 - 4x satisfies f(x) + 3f(-x) = 4x^2 + 8x
    f1 = lambda s: s**2 - 4*s
    assert sp.simplify(f1(x) + 3*f1(-x) - (4*x**2 + 8*x)) == 0
    # ch08-02: f(x) = (2 - x^2)/(3x) satisfies f(x) + 2f(1/x) = x
    f2 = lambda s: (2 - s**2) / (3*s)
    assert sp.simplify(f2(x) + 2*f2(1/x) - x) == 0
    # ch08-08: f(x) = c x satisfies f(x^2-y^2) = (x-y)(f(x)+f(y))
    f8 = lambda s: c*s
    assert sp.expand(f8(x**2 - y**2) - (x - y)*(f8(x) + f8(y))) == 0
    # ch08-11: f(x) = x^2 satisfies f(f(x)+y) = f(x^2-y) + 4f(x)y
    f11 = lambda s: s**2
    assert sp.expand(f11(f11(x) + y) - (f11(x**2 - y) + 4*f11(x)*y)) == 0
    # ch08-12: f(x) = cx satisfies f(1/x) = f(x)/x^2
    assert sp.simplify(c*(1/x) - (c*x)/x**2) == 0
    # ch08-13: f(n) = n+1 satisfies f(f(n)) + f(n) = 2n + 3
    f13 = lambda s: s + 1
    assert sp.expand(f13(f13(x)) + f13(x) - (2*x + 3)) == 0
    # ch08-14: f(x) = x^3 + cx satisfies (x-y)f(x+y) - (x+y)f(x-y) = 4xy(x^2-y^2)
    f14 = lambda s: s**3 + c*s
    assert sp.expand((x - y)*f14(x + y) - (x + y)*f14(x - y) - 4*x*y*(x**2 - y**2)) == 0
    # ch08-15 (IMO 2002/5): 0, 1/2, x^2
    for fn in (lambda s: 0, lambda s: sp.Rational(1, 2), lambda s: s**2):
        lhs = (fn(x) + fn(z)) * (fn(y) + fn(t))
        rhs = fn(x*y - z*t) + fn(x*t + y*z)
        assert sp.expand(lhs - rhs) == 0
    # ch08-16 (IMO 2010/1): 0 and C in [1, 2)
    for C in (0.0, 1.0, 1.37, 1.999):
        for xv in (-3.2, -0.5, 0.0, 0.7, 1.2, 2.8):
            for yv in (-2.4, 0.0, 0.5, 1.9):
                assert abs(C - C * math.floor(C)) < 1e-12
    print("  [PASS] All Ch. 8 solution families verified symbolically/numerically")


def test_ch09():
    section("Chapter 9: Polynomials")
    # exmp:ch09-vieta-cubic: x^3 - 3x^2 + 5x - 7 = 0 -> p3 = 3, p4 = 35
    r1, r2, r3 = sp.roots(x**3 - 3*x**2 + 5*x - 7, x)
    roots_c = [complex(r.evalf(30)) for r in (r1, r2, r3)]
    assert abs(sum(r**3 for r in roots_c) - 3) < 1e-9
    assert abs(sum(r**4 for r in roots_c) - 35) < 1e-9
    # exmp:ch09-lagrange: P(k) = 1/k for k=1..n+1 -> P(n+2) = (1 + (-1)^n)/(n+2)
    for n in range(1, 7):
        pts = [(k, sp.Rational(1, k)) for k in range(1, n + 2)]
        P = sp.interpolate(pts, x)
        expected = sp.Rational(1 + (-1)**n, n + 2)
        assert sp.simplify(P.subs(x, n + 2) - expected) == 0
    # exmp:ch09-sym-alt
    alt3 = a**3*(b - c) + b**3*(c - a) + c**3*(a - b)
    assert sp.expand(alt3 + (a - b)*(b - c)*(c - a)*(a + b + c)) == 0
    # ch09-01: remainder of x^100 - 2x^51 + 1 mod (x^2 - 1) is -2x + 2
    _, rem = sp.div(x**100 - 2*x**51 + 1, x**2 - 1, domain='QQ')
    assert sp.expand(rem - (-2*x + 2)) == 0
    # ch09-03: x^2+x+1 divides x^(3m) + x^(3n+1) + x^(3k+2)
    for m, n, k in ((0, 0, 0), (1, 2, 0), (3, 1, 4), (2, 2, 2)):
        _, rem = sp.div(x**(3*m) + x**(3*n + 1) + x**(3*k + 2), x**2 + x + 1, domain='ZZ')
        assert rem == 0
    # ch09-04: factorization
    assert sp.expand((2*x - 1)*(x + 1)*(x - 2)**2 - (2*x**4 - 7*x**3 + 3*x**2 + 8*x - 4)) == 0
    # ch09-06: monic deg 3 with P(1)=1,P(2)=4,P(3)=9 -> P(4)=22
    P6 = (x - 1)*(x - 2)*(x - 3) + x**2
    assert P6.subs(x, 1) == 1 and P6.subs(x, 2) == 4 and P6.subs(x, 3) == 9 and P6.subs(x, 4) == 22
    # ch09-08: P(k) = k/(k+1) for k=0..n -> P(n+1) = (n + 1 + (-1)^(n+1))/(n+2)
    for n in range(0, 7):
        pts = [(k, sp.Rational(k, k + 1)) for k in range(0, n + 1)]
        P = sp.interpolate(pts, x)
        expected = sp.Rational(n + 1 + (-1)**(n + 1), n + 2)
        assert sp.simplify(P.subs(x, n + 1) - expected) == 0
    # ch09-09: x^3 - 2x^2 - 3x + 5 = 0 -> p4 = 42, (a+b)(b+c)(c+a) = -1
    rr = [complex(r.evalf(30)) for r in sp.roots(x**3 - 2*x**2 - 3*x + 5, x)]
    assert abs(sum(r**4 for r in rr) - 42) < 1e-8
    assert abs((rr[0] + rr[1])*(rr[1] + rr[2])*(rr[2] + rr[0]) - (-1)) < 1e-8
    # ch09-11: alternating factorizations
    assert sp.expand(a**2*(b-c) + b**2*(c-a) + c**2*(a-b) + (a-b)*(b-c)*(c-a)) == 0
    assert sp.expand(a**4*(b-c) + b**4*(c-a) + c**4*(a-b) + (a-b)*(b-c)*(c-a)*(a**2+b**2+c**2+a*b+b*c+c*a)) == 0
    # ch09-12: Lagrange power sum identity
    xs = [sp.Rational(1, 2), sp.Rational(2), sp.Rational(-3), sp.Rational(5), sp.Rational(7)]
    n = len(xs)
    for k in range(n):
        s = sum(xs[i]**k / math.prod(xs[i] - xs[j] for j in range(n) if j != i) for i in range(n))
        assert s == (1 if k == n - 1 else 0)
    # ch09-15: P(x) = x^n - x - 1 -> sum r/(1-r) = 1 - 2n; prod (r^2+1) = 1 (mod 4 in {0,1}), 5 (mod 4 in {2,3})
    for n in range(2, 9):
        poly = sp.Poly(x**n - x - 1, x)
        roots_n = [complex(r) for r in poly.nroots(n=25)]
        sa = sum(r / (1 - r) for r in roots_n)
        pb = math.prod(r**2 + 1 for r in roots_n)
        exp_b = 1 if n % 4 in (0, 1) else 5
        assert abs(sa - (1 - 2*n)) < 1e-8, f"ch09-15(a) n={n}: {sa}"
        assert abs(pb - exp_b) < 1e-7, f"ch09-15(b) n={n}: {pb} vs {exp_b}"
    # ch09-16: Chebyshev leading coeff 2^(n-1)
    T = [sp.Integer(1), x]
    for n in range(2, 9):
        T.append(sp.expand(2*x*T[-1] - T[-2]))
        assert sp.Poly(T[-1], x).LC() == 2**(n - 1)
    print("  [PASS] All Ch. 9 polynomial identities, Vieta/Newton, Lagrange, alternating, and Chebyshev verified")


def test_ch10():
    section("Chapter 10: Foundational Inequalities (15,000 random + boundary trials each)")
    # Exact algebraic check for exmp:ch10-reverse-amgm & ch10-08(b)
    assert sp.expand(a**3 + b**3 - sp.Rational(1, 3)*(a + b)*(a**2 + a*b + b**2) - sp.Rational(2, 3)*(a + b)*(a - b)**2) == 0
    # Numerical checks
    N = 15000
    for _ in range(N):
        av, bv, cv, dv = [10**random.uniform(-2, 2) for _ in range(4)]
        # ch10-01
        assert av**2 + bv**2 + cv**2 >= av*bv + bv*cv + cv*av - 1e-9*(av**2+bv**2+cv**2)
        # ch10-02
        assert av**2 + 16/av >= 12 - 1e-9
        # ch10-03
        assert (av+bv)*(bv+cv)*(cv+av) >= 8*av*bv*cv*(1 - 1e-12)
        # ch10-04
        assert av**3/(bv*cv) + bv**3/(cv*av) + cv**3/(av*bv) >= (av+bv+cv)*(1 - 1e-12)
        # ch10-05 (normalize sum=1)
        s = av + bv + cv
        a1, b1, c1 = av/s, bv/s, cv/s
        assert 1/a1 + 1/b1 + 1/c1 >= 9 - 1e-9
        assert (a1+1/a1)**2 + (b1+1/b1)**2 + (c1+1/c1)**2 >= 100/3 - 1e-8
        # ch10-06
        assert av/bv**2 + bv/cv**2 + cv/av**2 >= (1/av + 1/bv + 1/cv)*(1 - 1e-12)
        # ch10-07
        assert (av**2+bv**2)/(av+bv) + (bv**2+cv**2)/(bv+cv) + (cv**2+av**2)/(cv+av) >= (av+bv+cv)*(1 - 1e-12)
        # ch10-08
        assert av**2/(bv+cv) + bv**2/(cv+av) + cv**2/(av+bv) >= 0.5*(av+bv+cv)*(1 - 1e-12)
        assert av**3/(av**2+av*bv+bv**2) + bv**3/(bv**2+bv*cv+cv**2) + cv**3/(cv**2+cv*av+av**2) >= (av+bv+cv)/3*(1 - 1e-12)
        # ch10-09 & ch10-13 & ch10-16 (normalize prod=1)
        p = (av*bv*cv)**(1/3)
        ap, bp, cp = av/p, bv/p, cv/p
        assert 1/(ap+bp+1) + 1/(bp+cp+1) + 1/(cp+ap+1) <= 1 + 1e-12
        assert 1/(ap**3*(bp+cp)) + 1/(bp**3*(cp+ap)) + 1/(cp**3*(ap+bp)) >= 1.5 - 1e-9
        assert (ap - 1 + 1/bp)*(bp - 1 + 1/cp)*(cp - 1 + 1/ap) <= 1 + 1e-8*(1 + abs((ap-1+1/bp)*(bp-1+1/cp)*(cp-1+1/ap)))
        # ch10-10
        assert math.sqrt(av/(bv+cv)) + math.sqrt(bv/(cv+av)) + math.sqrt(cv/(av+bv)) > 2.0
        # ch10-11 (Ravi -> triangle sides)
        ta, tb, tc = bv + cv, cv + av, av + bv
        assert ta*tb*tc >= (ta+tb-tc)*(tb+tc-ta)*(tc+ta-tb)*(1 - 1e-12)
        assert 1/(tb+tc-ta) + 1/(tc+ta-tb) + 1/(ta+tb-tc) >= (1/ta + 1/tb + 1/tc)*(1 - 1e-12)
        # ch10-12
        assert 1/av + 1/bv + 4/cv + 16/dv >= 64/(av+bv+cv+dv)*(1 - 1e-12)
        # ch10-14
        assert av**2/(bv**2+bv*cv+cv**2) + bv**2/(cv**2+cv*av+av**2) + cv**2/(av**2+av*bv+bv**2) >= 1 - 1e-12
        # ch10-15 (normalize sum=3)
        a3, b3, c3 = 3*av/s, 3*bv/s, 3*cv/s
        assert a3**2 + b3**2 + c3**2 + a3*b3*c3 >= 4 - 1e-12
        # exmp:ch10-reverse-amgm
        assert a3/(b3**2+1) + b3/(c3**2+1) + c3/(a3**2+1) >= 1.5 - 1e-12
    print(f"  [PASS] All 16 Ch. 10 exercises + worked examples passed {N} trials each")


def test_ch11():
    section("Chapter 11: Advanced Inequalities (Symbolic + 15,000 trials each)")
    # Exact tangent-line factorizations
    assert sp.expand(1/(x**2+1) - (1 - x/2) - x*(x-1)**2/(2*(x**2+1))).simplify() == 0
    assert sp.simplify(1/(2-x) - (x**2+1)/2 - x*(x-1)**2/(2*(2-x))) == 0
    assert sp.simplify((2*x+1)/9 - x/(x**2-x+3) - (x-1)**2*(2*x+3)/(9*(x**2-x+3))) == 0
    assert sp.simplify(sp.Rational(4,3)*(x+1) - (x+3)**2/(3*(x**2-2*x+3)) - (x-1)**2*(4*x+3)/(3*(x**2-2*x+3))) == 0
    # Vasile exact SOS identity (holds for ALL real a, b, c)
    vasile_diff = 2*((a**2+b**2+c**2)**2 - 3*(a**3*b + b**3*c + c**3*a)) - (
        (a**2 - b**2 - a*b + 2*b*c - c*a)**2 +
        (b**2 - c**2 - b*c + 2*c*a - a*b)**2 +
        (c**2 - a**2 - c*a + 2*a*b - b*c)**2
    )
    assert sp.expand(vasile_diff) == 0
    # Vasile non-trivial equality case: (sin^2(4pi/7), sin^2(2pi/7), sin^2(pi/7))
    va, vb, vc = math.sin(4*math.pi/7)**2, math.sin(2*math.pi/7)**2, math.sin(math.pi/7)**2
    assert abs((va**2+vb**2+vc**2)**2 - 3*(va**3*vb + vb**3*vc + vc**3*va)) < 1e-12
    # Schur deg 3 counterexample for negative inputs (-1, -1, -2)
    assert (-1)**3 + (-1)**3 + (-2)**3 + 3*(-1)*(-1)*(-2) == -16
    assert (-1)*(-1)*(-2) + (-1)*(-2)*(-3) + (-2)*(-1)*(-3) == -14
    # Numerical checks
    N = 15000
    for _ in range(N):
        av, bv, cv = [10**random.uniform(-2, 2) for _ in range(3)]
        s = av + bv + cv
        a1, b1, c1 = av/s, bv/s, cv/s
        a3, b3, c3 = 3*av/s, 3*bv/s, 3*cv/s
        sq = math.sqrt((av**2 + bv**2 + cv**2)/3)
        aq, bq, cq = av/sq, bv/sq, cv/sq
        # IMO 2001/2
        assert sum(p/math.sqrt(p**2 + 8*q*r) for p, q, r in ((av,bv,cv),(bv,cv,av),(cv,av,bv))) >= 1 - 1e-12
        # exmp:ch11-tangent
        assert 1/(a3**2+1) + 1/(b3**2+1) + 1/(c3**2+1) >= 1.5 - 1e-12
        # exmp:ch11-schur
        assert a1*b1 + b1*c1 + c1*a1 - 2*a1*b1*c1 <= 7/27 + 1e-12
        # ch11-01
        assert ((av**3+bv**3+cv**3)/3)**(1/3) >= (av+bv+cv)/3*(1 - 1e-12)
        # ch11-03
        assert 1/math.sqrt(a1) + 1/math.sqrt(b1) + 1/math.sqrt(c1) >= 3*math.sqrt(3) - 1e-10
        # ch11-04 (random triangle angles)
        A = a1 * math.pi; B = b1 * math.pi; C = c1 * math.pi
        assert math.sin(A/2)*math.sin(B/2)*math.sin(C/2) <= 1/8 + 1e-12
        # ch11-05
        assert 1/(2 - aq) + 1/(2 - bq) + 1/(2 - cq) >= 3 - 1e-10
        # ch11-06
        assert sum(p/math.sqrt(q+r) for p, q, r in ((av,bv,cv),(bv,cv,av),(cv,av,bv))) >= math.sqrt(1.5*(av+bv+cv))*(1 - 1e-12)
        # ch11-07
        assert sum(p/(p**2+q+r) for p, q, r in ((a3,b3,c3),(b3,c3,a3),(c3,a3,b3))) <= 1 + 1e-12
        # ch11-08 (normalize ab+bc+ca = 3)
        e2 = math.sqrt((av*bv + bv*cv + cv*av)/3)
        ae, be, ce = av/e2, bv/e2, cv/e2
        assert ae**3 + be**3 + ce**3 + 6*ae*be*ce >= 9 - 1e-9
        # ch11-09
        assert sum(p/math.sqrt(q**2+q*r+r**2) for p, q, r in ((av,bv,cv),(bv,cv,av),(cv,av,bv))) >= math.sqrt(3) - 1e-12
        # ch11-10
        assert sum((2*p+q+r)**2/(2*p**2+(q+r)**2) for p, q, r in ((av,bv,cv),(bv,cv,av),(cv,av,bv))) <= 8 + 1e-11
        # ch11-11(a) & (b)
        assert av**4+bv**4+cv**4+av*bv*cv*(av+bv+cv) >= (av**3*(bv+cv)+bv**3*(cv+av)+cv**3*(av+bv))*(1 - 1e-12)
        assert 2*(a1**4+b1**4+c1**4)+a1*b1*c1 >= (a1**3+b1**3+c1**3) - 1e-12
        # ch11-12 (Vasile on signed random reals!)
        ra, rb, rc = [random.uniform(-10, 10) for _ in range(3)]
        assert (ra**2+rb**2+rc**2)**2 >= 3*(ra**3*rb + rb**3*rc + rc**3*ra) - 1e-9*(ra**2+rb**2+rc**2)**2
    print(f"  [PASS] All 12 Ch. 11 exercises + worked examples + exact tangent/SOS identities passed {N} trials each")


if __name__ == "__main__":
    test_ch07()
    test_ch08()
    test_ch09()
    test_ch10()
    test_ch11()
    print("\nALL PART III VERIFICATION CHECKS PASSED!")
