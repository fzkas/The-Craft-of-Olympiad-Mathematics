# Notation and Conventions Register

**Status:** Locked in Phase 2. Every chapter and solution must use the macros defined in `commands.tex` and follow these exact conventions.

## Number Sets and Intervals
| Concept | Notation | LaTeX Macro | Convention |
|---|---|---|---|
| Positive integers | $\mathbb{N}$ | `\N` | $\mathbb{N} = \{1, 2, 3, \dots\}$ (excludes $0$) |
| Non-negative integers | $\mathbb{Z}_{\ge 0}$ | `\Znn` | $\{0, 1, 2, \dots\}$ |
| Integers, Rationals, Reals, Complex | $\mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | `\Z`, `\Q`, `\R`, `\C` | Standard blackboard bold |
| Positive reals | $\mathbb{R}_{>0}$ | `\Rpos` | Strictly positive real numbers |
| Floor / Ceiling / Fractional part | $\lfloor x \rfloor, \lceil x \rceil, \{x\}$ | `\floor{x}`, `\ceil{x}`, `\fracpart{x}` | $\{x\} = x - \lfloor x \rfloor \in [0,1)$ |

## Number Theory
| Concept | Notation | LaTeX Macro | Convention |
|---|---|---|---|
| Divisibility | $a \mid b$, $a \nmid b$ | `\mid`, `\nmid` | $b = ak$ for some $k \in \mathbb{Z}$ |
| Exact power divisibility | $p^k \parallel n$ | `\parallel` | $p^k \mid n$ and $p^{k+1} \nmid n$ |
| $p$-adic valuation | $\nu_p(n)$ | `\vp{p}{n}` or `\nu_p(n)` | Matches the syllabus notation $\nu_p$ |
| Greatest common divisor / LCM | $\gcd(a,b)$, $\operatorname{lcm}(a,b)$ | `\gcd`, `\lcm` | Always positive for nonzero inputs |
| Multiplicative order | $\operatorname{ord}_n(a)$ | `\ord_n(a)` | Least $k \ge 1$ with $a^k \equiv 1 \pmod n$ |
| Euler's totient / divisor count / sum | $\varphi(n)$, $\tau(n)$, $\sigma(n)$ | `\varphi`, `\tau`, `\sigma` | Standard definitions |
| Legendre symbol | $\left(\frac{a}{p}\right)$ | `\leg{a}{p}` | Defined for odd prime $p$ |
| Congruence | $a \equiv b \pmod m$ | `\equiv`, `\pmod{m}` | Standard spacing via `\pmod` |

## Algebra
| Concept | Notation | LaTeX Macro | Convention |
|---|---|---|---|
| Cyclic sum / product | $\sum_{\text{cyc}}, \prod_{\text{cyc}}$ | `\cyc`, `\cycp` | Over cyclic permutations of stated variables |
| Symmetric sum / product | $\sum_{\text{sym}}, \prod_{\text{sym}}$ | `\sym`, `\symp` | Over all permutations of stated variables |
| Polynomial ring | $\mathbb{Z}[x], \mathbb{R}[x]$ | `\Z[x]`, `\R[x]` | Introduced operationally without abstract ring theory |
| Real / imaginary part, conjugate | $\operatorname{Re} z, \operatorname{Im} z, \bar{z}$ | `\Re`, `\Im`, `\bar{z}` | Complex numbers |

## Combinatorics and Probability
| Concept | Notation | LaTeX Macro | Convention |
|---|---|---|---|
| Binomial coefficient | $\binom{n}{k}$ | `\binom{n}{k}` | $0$ if $k < 0$ or $k > n$ |
| Cardinality of a set | $|S|$ | `\abs{S}` | Number of elements |
| Probability / Expected value | $\mathbb{P}(A)$, $\mathbb{E}[X]$ | `\PP(A)`, `\EE[X]` | Blackboard bold |
| Simple graph | $G = (V, E)$ | — | Undirected, no loops/multiple edges unless stated |
| Vertex degree / neighborhood | $\deg(v)$, $N(v)$ | `\deg(v)` | Standard |

## Geometry
| Concept | Notation | LaTeX Macro | Convention |
|---|---|---|---|
| Standard triangle vertices/sides | $A, B, C$; $a, b, c$ | — | $a = BC$, $b = CA$, $c = AB$; $s = \frac{a+b+c}{2}$ |
| Standard triangle centers | $O, H, G, I, I_A, N_9$ | — | Circumcenter, orthocenter, centroid, incenter, $A$-excenter, nine-point center |
| Radii | $R, r, r_A$ | — | Circumradius, inradius, $A$-exradius |
| Directed angle mod $180^\circ$ | $\measuredangle ABC$ | `\dang ABC` | Counterclockwise rotation from line $BA$ to line $BC$ mod $180^\circ$ |
| Undirected angle | $\angle ABC$ | `\angle ABC` | Always in $[0^\circ, 180^\circ]$ |
| Segment length / signed length | $AB$ | — | Unsigned length unless explicitly declared directed |
| Line / segment / ray / arc | $AB$, $\overline{AB}$, $\overrightarrow{AB}$, $\widehat{AB}$ | `\seg{AB}`, `\ray{AB}`, `\arc{AB}` | Context clarifies line vs. length |
| Triangle / polygon area | $[ABC]$ | `\area{ABC}` | Positive area unless declared signed |
| Circumcircle of $\triangle ABC$ | $(ABC)$ | — | Shorthand matching modern Olympiad style |
| Power of a point | $\operatorname{Pow}(P, \omega)$ | `\Pow(P, \omega)` | $PO^2 - R^2$ |
| Cross-ratio | $(A, B; C, D)$ | — | Defined consistently in Ch. 20 |
| Inversion | $\Psi(O, r)$ | — | Circle of inversion centered at $O$ with radius $r$ |

## Cross-References and Difficulty Metadata
- Exercise difficulty: `\diff{1}` through `\diff{5}` (inline TikZ 5-pointed stars; grayscale-safe).
- Advanced marker: `\advanced` (subtle teal pill `[Advanced]`).
- Provenance tags: `\origtag` (`[Original]`), `\exsource{USAMO 2012/1}`.
- Exercise labels: `\label{ex:ch04-01}`, Hint labels: `\label{hint:ch04-01}`, Solution labels: `\label{sol:ch04-01}`.
