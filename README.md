# Erdős Problem #101 — Verified Finite Lower Bounds (Partial Result)

- **Public author name:** Txena
- **Problem link:** https://www.erdosproblems.com/101
- **Status:** Verified finite computational partial result (30 improvements over the collated baseline (`baseline.json`) for $t_4(n)$, $n \in [28,38] \cup [42,60]$)

## Summary of Result
For a finite point set $P \subset \mathbb{R}^2$ with **no five points collinear**, let $t_4(P)$ be the number of lines containing exactly four points of $P$, and $t_4(n) = \max_{|P|=n} t_4(P)$.

We provide exact algebraic witnesses improving the collated finite lower-bound baseline in `baseline.json` (compiled from Friedman's orchard table snapshot and literature references; note that OEIS `A006065` ends at $n=20$ and OEIS `A172992` is restricted to integer coordinates) for **30 values of $n$**:
- $n \in \{28, \dots, 38\}$ and $n \in \{42, \dots, 60\}$ (plus verification of all 40 configurations $n = 21, \dots, 60$).
- Highlight closed-form constructions:
  - **Fano-plane construction over $\mathbb{Q}(\zeta_7)$ (`fano36.py`):** $t_4(36) \ge 70$ (baseline 63) and $t_4(29) \ge 49$ (baseline 43).
  - **44-point configuration over $\mathbb{Q}(\sqrt{3})$ (`square44.py`):** $t_4(44) \ge 93$ (baseline 86).
- Full comparison table in `TABLE.md` and write-up in `SUBMISSION_DRAFT.md`.

## Repository Structure
- `verify.py` — Standalone exact-arithmetic verifier over $\mathbb{Q}[x]/(f(x))$ with certified dyadic rational root intervals (zero floating-point arithmetic), plus `--self-test` planted-bug controls.
- `checks/witness.py` — Standard export entry point delegating to `verify.py` (supports `--self-test`).
- `test_verify.py` — Planted-bug negative controls (perturbed coordinate, coincident points, inflated $t_4$, point at infinity, 5+ collinear points).
- `fano36.py` & `square44.py` — Independent exact algebraic verifiers for the two closed-form constructions.
- `witnesses/21.json` .. `witnesses/60.json` — Exact algebraic witnesses.
- `baseline.json`, `TABLE.md`, `SUBMISSION_DRAFT.md`, `CODEX_AUDIT.md` — Baseline provenance, comparison table, and submission draft.

## Reproduction
1. Run planted-bug self-test:
   ```bash
   python3 checks/witness.py --self-test
   ```
   (or `python3 verify.py --self-test`)
2. Run full exact verification of all 40 witnesses + `fano36.py` + `square44.py`:
   ```bash
   python3 checks/witness.py
   ```
   (or `python3 verify.py`)

## Pictures

Pictures of the 30 improved configurations are in [`figures/`](figures/README.md).

## Scope and limitations
- **What IS proved/verified:** Exact finite lower bounds $t_4(n) \ge k$ for all $n \in [21, 60]$ via exact algebraic arithmetic (zero floats), including 30 improvements over the collated baseline (`baseline.json`). Every configuration is certified to have no five collinear points, no coincident points, and exact 4-point line count $t_4(P)$.
- **What is NOT claimed:** This submission does **not** address the asymptotic conjecture $t_4(n) = o(n^2)$. Note that a December 2026 Lean 4 proof of the asymptotic statement (`ThVerg/erdos-101-102-104-588-655-lean`, unreviewed) has been reported elsewhere; our finite lower bounds are statements about individual $n$ and are independent of the asymptotic status.
- **Prior-work check (2026-12-22):** Checked `formal-conjectures`, `erdosproblemaday.com/problem/101`, OEIS `A006065`/`A172992`, and Friedman's table. No exhaustive literature search beyond these sources is claimed.
- **AI tools & audit disclosure:** Search, algebraic witness construction, and verification scripts were developed with Claude (Anthropic). An independent blind cross-family referee audit was performed by Codex (`gpt-6.3-astra`, recorded in `CODEX_AUDIT.md`), which verified all 40 witnesses and closed-form constructions and identified a pair-distinctness edge case in `verify.py` (fixed with regression test `m6`). The witness results and comparisons against `baseline.json` are independently re-checkable from scratch via `verify.py` (exact arithmetic, zero external dependencies); the provenance of the baseline sources themselves is documented in `SUBMISSION_DRAFT.md`.
