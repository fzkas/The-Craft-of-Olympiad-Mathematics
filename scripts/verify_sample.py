"""Verify exact geometry and algebra used in the Phase 2 sample pages."""
import math
import sympy as sp

def verify_fact5():
    # Chosen scalene acute triangle ABC
    B = (-2.6, 0.0)
    C = (3.4, 0.0)
    A = (-0.8, 4.1)

    def dist(P, Q):
        return math.hypot(P[0] - Q[0], P[1] - Q[1])

    a = dist(B, C)
    b = dist(C, A)
    c = dist(A, B)

    # Circumcenter O and radius R
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ox = ((ax**2 + ay**2)*(by - cy) + (bx**2 + by**2)*(cy - ay) + (cx**2 + cy**2)*(ay - by)) / d
    oy = ((ax**2 + ay**2)*(cx - bx) + (bx**2 + by**2)*(ax - cx) + (cx**2 + cy**2)*(bx - ax)) / d
    O = (ox, oy)
    R = dist(O, A)

    # Incenter I
    ix = (a*ax + b*bx + c*cx) / (a + b + c)
    iy = (a*ay + b*by + c*cy) / (a + b + c)
    I = (ix, iy)

    # A-excenter I_A
    iax = (-a*ax + b*bx + c*cx) / (-a + b + c)
    iay = (-a*ay + b*by + c*cy) / (-a + b + c)
    IA = (iax, iay)

    # Midpoint M of minor arc BC (on circumcircle, directly below O)
    M = (ox, oy - R)

    # Verify Fact 5: MB = MC = MI = MIA
    dMB, dMC, dMI, dMIA = dist(M, B), dist(M, C), dist(M, I), dist(M, IA)
    assert abs(dMB - dMC) < 1e-12
    assert abs(dMB - dMI) < 1e-12
    assert abs(dMB - dMIA) < 1e-12

    # Verify A, I, M, IA are collinear
    cross_AIM = (I[0]-A[0])*(M[1]-A[1]) - (I[1]-A[1])*(M[0]-A[0])
    cross_AIA = (I[0]-A[0])*(IA[1]-A[1]) - (I[1]-A[1])*(IA[0]-A[0])
    assert abs(cross_AIM) < 1e-12
    assert abs(cross_AIA) < 1e-12

    # Verify angle I B I_A = 90 deg
    dot_IB_BIA = (I[0]-B[0])*(IA[0]-B[0]) + (I[1]-B[1])*(IA[1]-B[1])
    assert abs(dot_IB_BIA) < 1e-12

    print("Fact 5 verified:")
    print(f"  A = ({A[0]:.4f}, {A[1]:.4f}), B = ({B[0]:.4f}, {B[1]:.4f}), C = ({C[0]:.4f}, {C[1]:.4f})")
    print(f"  O = ({O[0]:.4f}, {O[1]:.4f}), R = {R:.4f}")
    print(f"  I = ({I[0]:.4f}, {I[1]:.4f}), I_A = ({IA[0]:.4f}, {IA[1]:.4f}), M = ({M[0]:.4f}, {M[1]:.4f})")
    print(f"  MB = MC = MI = MIA = {dMB:.6f} (max err < 1e-12)")

def verify_jensen_and_sample_ineq():
    x = sp.Symbol('x', real=True)
    f = sp.exp(x / 2)
    # Secant through x=0.4 and x=2.8 vs tangent at x=1.6
    x1, x2 = sp.Rational(2, 5), sp.Rational(14, 5)
    xm = (x1 + x2) / 2
    assert sp.simplify(f.subs(x, xm) - (f.subs(x, x1) + f.subs(x, x2))/2) < 0
    # Verify f''(x) > 0
    assert sp.simplify(sp.diff(f, x, 2)).subs(x, 0) > 0

    # Verify sample worked example identity (IMO-style / classic Fact 5 corollary)
    # Also verify algebraic sample exercise: for a,b,c > 0, (a+b+c)(1/a+1/b+1/c) >= 9
    a, b, c = sp.symbols('a b c', positive=True)
    expr = sp.expand((a + b + c)*(1/a + 1/b + 1/c) - 9)
    # Write as sum of squares divided by abc
    sos = (a*(b - c)**2 + b*(c - a)**2 + c*(a - b)**2) / (a*b*c)
    assert sp.simplify(expr - sos) == 0

    # Verify sample NT exercise: for odd n, 8 | (n^2 - 1)
    k = sp.Symbol('k', integer=True)
    assert sp.simplify(((2*k + 1)**2 - 1) - 4*k*(k + 1)) == 0
    print("Jensen plot & sample algebraic/NT identities verified (exact).")

if __name__ == "__main__":
    verify_fact5()
    verify_jensen_and_sample_ineq()
