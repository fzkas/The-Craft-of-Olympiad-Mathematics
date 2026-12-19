# Mathematics Olympiad Textbook — Progress Tracker

**Primary Syllabus:** Evan Chen, *Unofficial syllabus for math olympiads* (31 January 2023)
**Format:** Two-volume single-repo build — Volume I (`main.tex`, Main Textbook + 3-Tier Hints + Appendices), Volume II (`solutions-manual.tex`, Complete Solutions Manual)
**Workflow Policy (updated 2026-12-18):** **Volume I-first** — complete all chapters, hints, mixed sets, and appendices in `main.tex` before authoring remaining Volume II solutions (`solutions/sol-ch12.tex` onward).
**Toolchain:** LuaLaTeX (`scrbook` + `STIX Two` + `Fira Sans/Mono` + `tcolorbox` + `tkz-euclide` + `pgfplots` + `biblatex`/`biber` + `imakeidx`) + Python `sympy 1.14.0`

## Phase Status

| Phase | Description | Status | Notes |
|---|---|---|---|
| Phase 1 | Research, syllabus analysis, 20-section blueprint | **Done** | Approved by user; 58 syllabus items mapped, 26 sources verified |
| Phase 2 | Project architecture, visual identity, sample pages | **Done** | Verified `sample.pdf` (10 pp, 0 errors, visually inspected) & `main.pdf` skeleton (24 pp, 0 errors) |
| Phase 3A | Part I: Foundations (Ch. 1–2) | **Done** | Ch. 1 (10 pp), Ch. 2 (8 pp), 28 exercises, 3-tier hints, full Vol. II solutions, QA passed |
| Phase 3B | Part II: Number Theory (Ch. 3–6) | **Done** | Ch. 3–6 (34 pp), 62 exercises, 3-tier hints, full Vol. II solutions, QA passed |
| Phase 3C | Part III: Algebra (Ch. 7–11) | **Done** | Ch. 7–11 (42 pp content), 75 exercises, 3-tier hints, full Vol. II solutions, QA passed |
| Phase 3D | Part IV: Combinatorics (Ch. 12–15) | **Done (Vol. I)** | Ch. 12–15 (28 pp content), 60 exercises, 3-tier hints, QA passed (Vol. II deferred) |
| Phase 3E | Part V: Geometry (Ch. 16–20) | **Done (Vol. I)** | Ch. 16–20 (40 pp content, 8 pp each), 75 exercises, 3-tier hints, 7 diagrams visually verified, QA passed (Vol. II deferred) |
| Phase 3F | Part VI: Mixed Sets & Appendices | **Done (Vol. I)** | Ch. 21 (4 pp, 30 ex), Appendices A–D (11 pp content), Cover/Preface finalized, 262 pp total, QA passed (Vol. II deferred) |
| Phase 4 | Full integration & cross-chapter audit | Planned | Zero broken refs, consistent notation, page layout |
| Phase 5 | Independent mathematical examiner review | Planned | Gate 4 adversarial audit |
| Phase 6 | Final publication PDFs & clean archive | Planned | Volume I + Volume II + reports |

## Phase 2 Verification Summary (2026-12-18)
- `sample.pdf`: Compiled cleanly via LuaLaTeX + `latexmk` + `biber` + `makeindex` (0 errors, 0 overfull/underfull hboxes, 0 undefined refs/cites, 10 pages including cover & backmatter prototype).
- Visual PNG inspection completed across cover, chapter opener, theorems, `tkz-euclide` Fact-5 diagram, `pgfplots` Jensen diagram, worked example, exercises, hints, solution, bibliography, and index.
- Issues caught and resolved during inspection: fixed `tkz-euclide` excenter construction via exact line intersection, migrated theorem declarations to `thmtools` so `cleveref` outputs `Lemma 16.1.2` accurately, fixed `Example 16.1` counter prefix, refined cover motif padding using exact `tkz-euclide` geometry, and tightened inline fraction spacing.
- `main.pdf` skeleton: Compiled cleanly (0 errors, 24 pages with frontmatter + 6 Part dividers + bibliography/index scaffold).

## Chapter Status

| Ch. | Title | Est. pp | Actual pp | Ex. Quota | Status |
|---:|---|---:|---:|---:|---|
| 1 | Proof, Sets, Functions & Induction | 6 | 10 | 14 | **Done** |
| 2 | Universal Heuristics | 6 | 8 | 14 | **Done** |
| 3 | Divisibility, Primes & Euclidean Algorithm | 6.5 | 8 | 15 | **Done** |
| 4 | Modular Arithmetic & Orders | 6.5 | 8 | 16 | **Done** |
| 5 | Valuations, Two Squares & Reciprocity | 7 | 10 | 16 | **Done** |
| 6 | Diophantine Equations & Descent | 6 | 8 | 15 | **Done** |
| 7 | Manipulation, $\sum/\prod$, Complex & Trig | 6.5 | 8 | 15 | **Done** |
| 8 | Functional Equations | 6.5 | 8 | 16 | **Done** |
| 9 | Univariate & Multivariate Polynomials | 6.5 | 9 | 16 | **Done** |
| 10 | Foundational Inequalities | 6.5 | 9 | 16 | **Done** |
| 11 | `[Advanced]` Convexity & Hölder | 4 | 8 | 12 | **Done** |
| 12 | Counting, Pigeonhole & Probability | 6.5 | 8 | 16 | **Done (Vol. I)** |
| 13 | Recursion, Recurrences & Generating Functions | 6 | 8 | 14 | **Done (Vol. I)** |
| 14 | Invariants, Extremal & Constructions | 5.5 | 5 | 14 | **Done (Vol. I)** |
| 15 | Graph Theory & Convex Hulls | 6 | 7 | 16 | **Done (Vol. I)** |
| 16 | Synthetic Geometry I | 7 | 8 | 16 | **Done (Vol. I)** |
| 17 | Synthetic Geometry II | 7 | 8 | 16 | **Done (Vol. I)** |
| 18 | Trig & Analytic Geometry | 7 | 8 | 15 | **Done (Vol. I)** |
| 19 | Inversive Geometry | 6.5 | 8 | 14 | **Done (Vol. I)** |
| 20 | Projective Geometry & Conics | 6.5 | 8 | 14 | **Done (Vol. I)** |
| VI | Mixed Olympiad Problem Sets | 6 | 4 | 30 | **Done (Vol. I)** |
| App. A–D | Theorem Ref, Calculus (`A11`), Proof Guide, Abbrev. | — | 11 | — | **Done (Vol. I)** |
