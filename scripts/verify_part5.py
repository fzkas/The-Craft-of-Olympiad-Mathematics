#!/usr/bin/env python3
"""
scripts/verify_part5.py
Independent numerical & symbolic verification of Part V (Chapters 16-20):
- Exact invariants of all 7 TikZ/tkz-euclide figures in figures/ch16..ch20/
- Key theorems, worked examples, and exercise calculations
"""

import cmath
import math
import sympy as sp

TOL = 1e-9

def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])

def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]

def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]

def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])

def add(p, q):
    return (p[0] + q[0], p[1] + q[1])

def scale(p, s):
    return (p[0]*s, p[1]*s)

def mid(p, q):
    return ((p[0] + q[0])/2, (p[1] + q[1])/2)

def circumcenter(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax*(by - cy) + bx*(cy - ay) + cx*(ay - by))
    ux = ((ax*ax + ay*ay)*(by - cy) + (bx*bx + by*by)*(cy - ay) + (cx*cx + cy*cy)*(ay - by)) / d
    uy = ((ax*ax + ay*ay)*(cx - bx) + (bx*bx + by*by)*(ax - cx) + (cx*cx + cy*cy)*(bx - ax)) / d
    return (ux, uy)

def incenter(A, B, C):
    a = dist(B, C); b = dist(C, A); c = dist(A, B)
    return ((a*A[0] + b*B[0] + c*C[0])/(a+b+c), (a*A[1] + b*B[1] + c*C[1])/(a+b+c))

def excenter_A(A, B, C):
    a = dist(B, C); b = dist(C, A); c = dist(A, B)
    return ((-a*A[0] + b*B[0] + c*C[0])/(-a+b+c), (-a*A[1] + b*B[1] + c*C[1])/(-a+b+c))

def orthocenter(A, B, C):
    O = circumcenter(A, B, C)
    return (A[0]+B[0]+C[0]-2*O[0], A[1]+B[1]+C[1]-2*O[1])

def project(P, A, B):
    v = sub(B, A)
    t = dot(sub(P, A), v) / dot(v, v)
    return add(A, scale(v, t))

def reflect_line(P, A, B):
    H = project(P, A, B)
    return (2*H[0] - P[0], 2*H[1] - P[1])

def inter_ll(A, B, C, D):
    x1, y1 = A; x2, y2 = B; x3, y3 = C; x4, y4 = D
    den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
    t = ((x1-x3)*(y3-y4) - (y1-y3)*(x3-x4)) / den
    return (x1 + t*(x2-x1), y1 + t*(y2-y1))

def inter_cc(O1, r1, O2, r2):
    d = dist(O1, O2)
    a = (r1*r1 - r2*r2 + d*d) / (2*d)
    h = math.sqrt(r1*r1 - a*a)
    u = scale(sub(O2, O1), 1/d)
    p = add(O1, scale(u, a))
    n = (-u[1], u[0])
    return add(p, scale(n, h)), sub(p, scale(n, h))

def cross_ratio_1d(a, b, c, d):
    return ((c - a) * (d - b)) / ((b - c) * (a - d))

def assert_close(val, target, msg, tol=TOL):
    assert abs(val - target) < tol, f"FAIL {msg}: got {val}, expected {target}"

# ============================================================================
# 1. Verify all 7 Part V diagrams
# ============================================================================
def verify_figures():
    # Fig 16.1: fact5-diagram.tex
    A, B, C = (-0.8, 4.1), (-2.6, 0.0), (3.4, 0.0)
    O = circumcenter(A, B, C)
    R = dist(O, A)
    I = incenter(A, B, C)
    IA = excenter_A(A, B, C)
    M = mid(I, IA)
    assert_close(dist(M, O), R, "fact5 M on (ABC)")
    mb = dist(M, B)
    assert_close(dist(M, C), mb, "fact5 MB=MC")
    assert_close(dist(M, I), mb, "fact5 MB=MI")
    assert_close(dist(M, IA), mb, "fact5 MB=MIA")
    assert_close(dot(sub(I, B), sub(IA, B)), 0.0, "fact5 angle IBI_A = 90")

    # Fig 16.2: orthocenter-reflections.tex
    A, B, C = (-0.8, 3.8), (-2.6, 0.0), (3.2, 0.0)
    O = circumcenter(A, B, C)
    R = dist(O, A)
    H = orthocenter(A, B, C)
    D = project(A, B, C)
    HA = reflect_line(H, B, C)
    assert_close(dist(HA, O), R, "ortho H_A on (ABC)")
    assert_close(dist(H, D), dist(D, HA), "ortho HD = D H_A")

    # Fig 17.1: radical-axis.tex
    O1, r1 = (-0.2, 1.45), 1.65
    O2, r2 = (-1.45, -0.8), 1.60
    O3, r3 = (1.55, -0.55), 1.80
    A1, A2 = inter_cc(O1, r1, O2, r2)
    B1, B2 = inter_cc(O2, r2, O3, r3)
    C1, C2 = inter_cc(O3, r3, O1, r1)
    K = inter_ll(A1, A2, B1, B2)
    p1 = dist(K, O1)**2 - r1**2
    p2 = dist(K, O2)**2 - r2**2
    p3 = dist(K, O3)**2 - r3**2
    assert_close(p1, p2, "radical axis pow1=pow2")
    assert_close(p2, p3, "radical axis pow2=pow3")
    assert_close(cross(sub(C2, C1), sub(K, C1)), 0.0, "radical center K on C1C2")

    # Fig 17.2: spiral-similarity.tex
    M = (0.0, 0.0)
    A = (-2.5, 0.6)
    B = (-1.0, 2.3)
    ang = math.radians(-68)
    def spir(p):
        z = complex(*p) * cmath.exp(1j * ang) * 1.25
        return (z.real, z.imag)
    C, D = spir(A), spir(B)
    P = inter_ll(A, C, B, D)
    O1 = circumcenter(P, A, B)
    O2 = circumcenter(P, C, D)
    assert_close(dist(M, O1), dist(P, O1), "spiral M on (PAB)")
    assert_close(dist(M, O2), dist(P, O2), "spiral M on (PCD)")

    # Fig 18.1: unit-circle-complex.tex
    a = cmath.exp(1j * math.radians(108))
    b = cmath.exp(1j * math.radians(212))
    c = cmath.exp(1j * math.radians(342))
    h_cx = a + b + c
    A, B, C = (a.real, a.imag), (b.real, b.imag), (c.real, c.imag)
    H = orthocenter(A, B, C)
    assert_close(dist(H, (h_cx.real, h_cx.imag)), 0.0, "complex H = a+b+c")
    d_cx = 0.5 * (a + b + c - b*c/a)
    D = project(A, B, C)
    assert_close(dist(D, (d_cx.real, d_cx.imag)), 0.0, "complex altitude foot d")
    assert_close(dot(sub(mid(B, C), (0, 0)), sub(C, B)), 0.0, "complex OM perp BC")

    # Fig 19.1: inversion-mapping.tex
    O = (0.0, 0.0); R = 2.0
    Cc = (1.3, 0.0); A = (2.6, 0.0)
    As_exact = (R*R / 2.6, 0.0)
    As_fig = (1.5385, 0.0)
    assert_close(dist(As_exact, As_fig), 0.0, "inversion A* approx", tol=1e-4)
    # Sample point P at 62 deg from C
    th = math.radians(62)
    P = (Cc[0] + 1.3*math.cos(th), 1.3*math.sin(th))
    assert_close(dist(P, Cc), 1.3, "inversion P on gamma")
    Ps_x = As_exact[0]
    Ps = (Ps_x, P[1] * Ps_x / P[0])
    assert_close(dist(O, P) * dist(O, Ps), R*R, "inversion OP * OP* = R^2")

    # Fig 20.1: harmonic-polar.tex
    O = (0.0, 0.0); r = 1.8; P = (4.1, 0.0)
    tx = r*r / P[0]
    ty = math.sqrt(r*r - tx*tx)
    A, B = (tx, ty), (tx, -ty)
    assert_close(dot(sub(A, O), sub(P, A)), 0.0, "polar tangent OA perp PA")
    Sdir = (-0.5, 0.72)
    # Parametrize P + t*(Sdir - P)
    vx, vy = sub(Sdir, P)
    qa = vx*vx + vy*vy
    qb = 2*(P[0]*vx + P[1]*vy)
    qc = P[0]*P[0] + P[1]*P[1] - r*r
    disc = math.sqrt(qb*qb - 4*qa*qc)
    t1 = (-qb - disc)/(2*qa)  # closer point D
    t2 = (-qb + disc)/(2*qa)  # farther point C
    D = add(P, scale((vx, vy), t1))
    C = add(P, scale((vx, vy), t2))
    Q = inter_ll(P, Sdir, A, B)
    tQ = (Q[0] - P[0]) / vx
    cr = cross_ratio_1d(0.0, tQ, t2, t1)
    assert_close(cr, -1.0, "polar harmonic bundle (P, Q; C, D) = -1")
    # Also check Q lies between D and C on the secant!
    assert t1 < tQ < t2, f"FAIL Q order: t1={t1}, tQ={tQ}, t2={t2}"

    print("[OK] All 7 Part V diagrams verified.")

# ============================================================================
# 2. Verify Ch. 16-20 theorems, worked examples & exercises
# ============================================================================
def verify_ch16():
    # ch16-01: angle A = 52 deg
    angA = 52
    assert 2*angA == 104
    assert 90 + angA/2 == 116
    assert 90 - angA/2 == 64
    assert 180 - angA == 128
    # ch16-02: AB=6, AC=10, BC=12
    BD = 12 * 6 / 16
    DC = 12 * 10 / 16
    assert_close(BD, 4.5, "ch16-02 BD")
    assert_close(DC, 7.5, "ch16-02 DC")
    # ch16-09, ch16-12 (Iran Incenter), ch16-14, ch16-15, ch16-16 (Euler OI^2 = R^2 - 2Rr)
    A, B, C = (-1.1, 4.3), (-2.9, 0.0), (3.5, 0.0)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    s = (a + b + c) / 2
    area = 0.5 * abs(cross(sub(B, A), sub(C, A)))
    r = area / s
    O = circumcenter(A, B, C)
    R = dist(O, A)
    I = incenter(A, B, C)
    H = orthocenter(A, B, C)
    # ch16-09: AD^2 = AB*AC - BD*DC
    D_bis = add(B, scale(sub(C, B), c/(b+c)))
    assert_close(dist(A, D_bis)**2, c*b - dist(B, D_bis)*dist(D_bis, C), "ch16-09 angle bisector length")
    # ch16-11: OA perp EF
    E = project(B, C, A); F = project(C, A, B)
    assert_close(dot(sub(A, O), sub(E, F)), 0.0, "ch16-11 OA perp EF")
    # ch16-12: Iran Incenter Lemma (K = BI cap EF -> angle BKC = 90)
    Et = project(I, C, A); Ft = project(I, A, B)
    K = inter_ll(B, I, Et, Ft)
    assert_close(dot(sub(B, K), sub(C, K)), 0.0, "ch16-12 Iran Incenter BKC=90")
    # ch16-14: circumcenter of BHC has radius R
    OA = circumcenter(B, H, C)
    assert_close(dist(OA, B), R, "ch16-14 R(BHC)=R")
    # ch16-15: antipode of D on incircle -> AQ hits excircle touchpoint Q (BD = CQ)
    Dt = project(I, B, C)
    P = (2*I[0] - Dt[0], 2*I[1] - Dt[1])
    Q = inter_ll(A, P, B, C)
    assert_close(dist(B, Dt), dist(C, Q), "ch16-15 BD=CQ")
    # ch16-16: Euler OI^2 = R^2 - 2Rr
    assert_close(dist(O, I)**2, R*R - 2*R*r, "ch16-16 OI^2 = R^2 - 2Rr")
    print("[OK] Chapter 16 verified.")

def verify_ch17():
    # ch17-01: d=10, r=6
    assert 10**2 - 6**2 == 64 and math.sqrt(64) == 8
    # ch17-02: BD/DC = 2/3, CE/EA = 4/6 = 2/3 -> AF/FB = 9/4
    ratio = 1 / ((2/3) * (4/6))
    assert_close(ratio, 9/4, "ch17-02 AF/FB")
    # ch17-08: orthic axis X, Y, Z collinear and on rad axis of (ABC) and nine-point circle
    A, B, C = (-1.1, 4.3), (-2.9, 0.0), (3.5, 0.0)
    O = circumcenter(A, B, C); R = dist(O, A)
    H = orthocenter(A, B, C)
    N9 = mid(O, H); R9 = R/2
    D, E, F = project(A, B, C), project(B, C, A), project(C, A, B)
    X = inter_ll(E, F, B, C)
    Y = inter_ll(F, D, C, A)
    Z = inter_ll(D, E, A, B)
    assert_close(cross(sub(Y, X), sub(Z, X)), 0.0, "ch17-08 X,Y,Z collinear")
    for name, Pt in [('X', X), ('Y', Y), ('Z', Z)]:
        assert_close(dist(Pt, O)**2 - R**2, dist(Pt, N9)**2 - R9**2, f"ch17-08 {name} on rad axis")
    # ch17-14: Butterfly theorem
    thA, thB = math.radians(200), math.radians(335)
    A = (math.cos(thA), math.sin(thA))
    B = (math.cos(thB), math.sin(thB))
    M = mid(A, B)
    def chord_through(M, ang):
        v = (math.cos(ang), math.sin(ang))
        qa = 1.0
        qb = 2*dot(M, v)
        qc = dot(M, M) - 1.0
        disc = math.sqrt(qb*qb - 4*qa*qc)
        t1, t2 = (-qb - disc)/2, (-qb + disc)/2
        return add(M, scale(v, t1)), add(M, scale(v, t2))
    C, D = chord_through(M, math.radians(52))
    E, F = chord_through(M, math.radians(118))
    X = inter_ll(C, E, A, B)
    Y = inter_ll(D, F, A, B)
    assert_close(dist(M, X), dist(M, Y), "ch17-14 Butterfly MX=MY")
    # ch17-15: Euler OH^2 = 9R^2 - (a^2+b^2+c^2)
    A, B, C = (-1.1, 4.3), (-2.9, 0.0), (3.5, 0.0)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    O = circumcenter(A, B, C); R = dist(O, A); H = orthocenter(A, B, C)
    assert_close(dist(O, H)**2, 9*R*R - (a*a + b*b + c*c), "ch17-15 OH^2 = 9R^2-(a^2+b^2+c^2)")
    print("[OK] Chapter 17 verified.")

def verify_ch18():
    # ch18-01: a=14, b=13, c=15
    a, b, c = 14, 13, 15
    m_a = math.sqrt((2*b*b + 2*c*c - a*a)/4)
    assert_close(m_a, 2*math.sqrt(37), "ch18-01 m_a")
    m = a * c / (b + c)
    n = a * b / (b + c)
    w_a = math.sqrt(b*c - m*n)
    assert_close(w_a, 3*math.sqrt(65)/2, "ch18-01 w_a")
    # ch18-02: tangent intersection at a=1, b=i is 1+i
    assert_close(abs(2*1*1j/(1+1j) - (1+1j)), 0.0, "ch18-02 2ab/(a+b) = 1+i")
    # ch18-05: D on BC with BD:DC=2:3 -> (0:3:2), E on CA with CE:EA=1:4 -> (1:0:4)
    # P = (1 : 6 : 4), AP:PD = (6+4):1 = 10:1
    P = sp.Matrix([1, 6, 4])
    A, D = sp.Matrix([1, 0, 0]), sp.Matrix([0, 3, 2])
    assert P == A + 2*D
    assert_close((6+4)/1, 10.0, "ch18-05 AP:PD")
    # ch18-07, ch18-08, ch18-11, ch18-12, ch18-13, ch18-14
    x = cmath.exp(1j * 0.5)
    y = cmath.exp(1j * 1.9)
    z = cmath.exp(1j * 3.7)
    a_c, b_c, c_c = x*x, y*y, z*z
    # ch18-07: reflection of H across BC is -bc/a
    h_c = a_c + b_c + c_c
    ha_c = b_c + c_c - b_c*c_c * h_c.conjugate()
    assert_close(abs(ha_c - (-b_c*c_c/a_c)), 0.0, "ch18-07 H_A = -bc/a")
    # ch18-08: I = -(xy+yz+zx), I_A = xy+xz-yz -> midpoint = xy on unit circle
    i_c = -(x*y + y*z + z*x)
    ia_c = x*y + z*x - y*z
    assert_close(abs(0.5*(i_c + ia_c) - (-y*z)), 0.0, "ch18-08 midpoint II_A = -yz")
    assert_close(abs(-y*z), 1.0, "ch18-08 midpoint on unit circle")
    # ch18-11: nine-point circle center (a+b+c)/2
    n9 = 0.5*(a_c + b_c + c_c)
    for name, pt in [('m_a', 0.5*(b_c+c_c)), ('d', 0.5*(a_c+b_c+c_c-b_c*c_c/a_c)), ('p_a', 0.5*(a_c+h_c))]:
        assert_close(abs(pt - n9), 0.5, f"ch18-11 {name} on nine-point")
    # ch18-12: AT is symmedian
    t_c = 2*b_c*c_c / (b_c + c_c)
    m_c = 0.5*(b_c + c_c)
    ang1 = cmath.phase((t_c - a_c) / (b_c - a_c))
    ang2 = cmath.phase((c_c - a_c) / (m_c - a_c))
    assert_close(math.sin(ang1 - ang2), 0.0, "ch18-12 AT is symmedian")
    # ch18-13: AI^2 = bc(s-a)/s (symbolic)
    a_s, b_s, c_s = sp.symbols('a b c', positive=True)
    s_s = (a_s + b_s + c_s)/2
    # v = I - A = (a-s_sum, b, c)/(2s) = (-(b+c), b, c)/(2s)
    vx, vy, vz = -(b_s+c_s)/(2*s_s), b_s/(2*s_s), c_s/(2*s_s)
    dist2 = sp.simplify(-a_s**2*vy*vz - b_s**2*vz*vx - c_s**2*vx*vy)
    target = sp.simplify(b_s*c_s*(s_s - a_s)/s_s)
    assert sp.simplify(dist2 - target) == 0, f"FAIL ch18-13: {dist2} != {target}"
    # ch18-14: Napoleon via omega = exp(2*pi*i/3)
    w = sp.symbols('w')
    A_z, B_z, C_z = sp.symbols('A B C')
    # External equilateral centers for CCW A,B,C: X = (B + C - w^2(C-B)...)/3
    # Using D = B - w^2(C-B) = (1+w^2)B - w^2 C = -w B - w^2 C
    X = sp.expand((B_z + C_z + (-w*B_z - w**2*C_z)) / 3)
    Y = sp.expand((C_z + A_z + (-w*C_z - w**2*A_z)) / 3)
    Z = sp.expand((A_z + B_z + (-w*A_z - w**2*B_z)) / 3)
    cyc = w**2 + w + 1
    assert sp.rem(sp.expand(X + Y + Z - (A_z + B_z + C_z)), cyc, w) == 0
    assert sp.rem(sp.expand(X + w**2*Y + w*Z), cyc, w) == 0
    print("[OK] Chapter 18 verified.")

def verify_ch19():
    # ch19-01: O=(0,0), R=6
    # (a) P=(3,4) -> OP^2 = 25 -> P* = (108/25, 144/25)
    assert_close(dist((0,0), (3,4)) * dist((0,0), (108/25, 144/25)), 36, "ch19-01a")
    # (b) x=3 -> circle through (0,0) and (12,0), center (6,0), r=6
    for y in [0, 3, -5, 12]:
        d2 = 3*3 + y*y
        px, py = 36*3/d2, 36*y/d2
        assert_close((px-6)**2 + py**2, 36, "ch19-01b")
    # (c) (x-2)^2 + y^2 = 4 -> diameter (0,0)-(4,0) -> x = 9
    for ang in [0.4, 1.2, 2.5]:
        x, y = 2 + 2*math.cos(ang), 2*math.sin(ang)
        assert_close(36*x/(x*x + y*y), 9.0, "ch19-01c")
    # ch19-02: OA=4, OB=6, AB=5, R=12
    assert_close(144/4, 36, "ch19-02 OA*")
    assert_close(144/6, 24, "ch19-02 OB*")
    assert_close(144*5/(4*6), 30, "ch19-02 A*B*")
    # ch19-04: r* = R^2 r / |d^2 - r^2|
    O, R, Cc, r = (0, 0), 5.0, (7.0, 0), 2.5
    d = 7.0
    r_star = R*R*r / abs(d*d - r*r)
    pts = []
    for ang in [0, 1.1, 2.3, 4.0]:
        px, py = Cc[0] + r*math.cos(ang), Cc[1] + r*math.sin(ang)
        k = R*R / (px*px + py*py)
        pts.append((px*k, py*k))
    O_star = circumcenter(pts[0], pts[1], pts[2])
    assert_close(O_star[1], 0.0, "ch19-04 center on OC")
    assert_close(dist(O_star, pts[3]), r_star, "ch19-04 exact r*")
    # ch19-13: Feuerbach's theorem (nine-point circle tangent internally to incircle)
    A, B, C = (-1.1, 4.3), (-2.9, 0.0), (3.5, 0.0)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    s = (a+b+c)/2
    area = 0.5*abs(cross(sub(B, A), sub(C, A)))
    r = area / s
    O = circumcenter(A, B, C); R = dist(O, A)
    H = orthocenter(A, B, C)
    N9 = mid(O, H); I = incenter(A, B, C)
    assert_close(dist(N9, I), R/2 - r, "ch19-13 Feuerbach internal tangency")
    print("[OK] Chapter 19 verified.")

def verify_ch20():
    # ch20-01: A=0, B=6, C=4, D=12
    assert_close(cross_ratio_1d(0, 6, 4, 12), -1.0, "ch20-01 (0,6;4,12)=-1")
    # (A, B; 3, inf) = -(3-0)/(6-3) = -1
    assert_close(-(3-0)/(6-3), -1.0, "ch20-01 (0,6;3,inf)=-1")
    # ch20-02: x^2/25 + y^2/9 = 1 -> a=5, b=3, c=4, e=4/5, PF1+PF2=10
    assert_close(math.sqrt(25-9), 4.0, "ch20-02 c=4")
    assert_close(4/5, 0.8, "ch20-02 e=0.8")
    # ch20-08 (IM perp AD) & ch20-13 (A, P, M collinear)
    A, B, C = (-1.1, 4.3), (-2.9, 0.0), (3.5, 0.0)
    I = incenter(A, B, C)
    D, E, F = project(I, B, C), project(I, C, A), project(I, A, B)
    M_x = inter_ll(E, F, B, C)
    assert_close(dot(sub(M_x, I), sub(D, A)), 0.0, "ch20-08 IM perp AD")
    M = mid(B, C)
    P = inter_ll(D, I, E, F)
    assert_close(cross(sub(P, A), sub(M, A)), 0.0, "ch20-13 A, P, M collinear")
    # ch20-14: rectangular hyperbola xy = 1 -> orthocenter t4 = -1/(t1*t2*t3)
    t1, t2, t3 = 0.7, 2.1, -1.3
    t4 = -1/(t1*t2*t3)
    pts = [(t, 1/t) for t in (t1, t2, t3, t4)]
    H = orthocenter(pts[0], pts[1], pts[2])
    assert_close(dist(H, pts[3]), 0.0, "ch20-14 orthocenter on xy=1")
    # Brokard's Theorem (thm:brokard)
    angles = [0.2, 1.3, 2.9, 4.6]
    pA, pB, pC, pD = [(math.cos(t), math.sin(t)) for t in angles]
    pP = inter_ll(pA, pB, pC, pD)
    pQ = inter_ll(pA, pD, pB, pC)
    pR = inter_ll(pA, pC, pB, pD)
    assert_close(dot(pP, sub(pR, pQ)), 0.0, "Brokard OP perp QR")
    assert_close(dot(pQ, sub(pP, pR)), 0.0, "Brokard OQ perp RP")
    assert_close(dot(pR, sub(pQ, pP)), 0.0, "Brokard OR perp PQ")
    print("[OK] Chapter 20 verified.")

if __name__ == "__main__":
    verify_figures()
    verify_ch16()
    verify_ch17()
    verify_ch18()
    verify_ch19()
    verify_ch20()
    print("ALL PART V VERIFICATIONS PASSED!")
