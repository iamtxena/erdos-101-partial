# Independent Codex audit — Erdős #101 finite lower bounds

**Auditor:** Codex (`gpt-6.3-astra`, OpenAI), blind cross-family review (it did not see the author's verdict). Read-only sandbox; no files modified by the auditor.
**Author model:** Claude (Anthropic). **Date:** 2026-12-23. **Rounds:** 2 (stop rule: max 2).

## Round 1 — verdict YELLOW (mathematics sound)
- All 40 witnesses (21 ≤ n ≤ 60) verified; distinctness, no-five-collinear and exact algebraic + dyadic-interval arithmetic judged sound; all defining polynomials irreducible over Q.
- Closed forms verified: t4(29) ≥ 49, t4(36) ≥ 70 (Fano construction, line orbits 7/21/42) and t4(44) ≥ 93.
- 30 improvements over `baseline.json` verified arithmetically.
- Blocking findings:
  - **B1** reproduction text referenced artifacts absent from the export (archive, extra verifiers, search code);
  - **B2** "historical record" wording not substantiated beyond the collated baseline snapshot;
  - **B3** genuine verifier bug: coincident points could be skipped before the cross-product check (accepted (0,0),(1,0),(2,0),(2,0));
  - **B4** coefficient-ring reduction argument needed tightening.

## Fixes
- B3: every pair is now checked for projective distinctness before line enumeration; regression control `m6` added (6/6 negative controls rejected).
- B2: all improvement claims are stated relative to the dated `baseline.json` snapshot.
- B4: reduction modulo a prime ideal rewritten.
- B1: absent artifacts and the non-existent "third check" output removed from the reproduction text; README reproducibility claim restricted to witness results and comparisons against `baseline.json`.

## Round 2 — verdict YELLOW → all items resolved
- B2, B3, B4: PASS. All 40 witnesses, both closed forms and all six negative controls passed again. No further mathematical or verifier defect.
- B1: the remaining reproducibility wording flagged in round 2 (missing archive reference, expected output line, README qualification, this file) was corrected after the round.

## Scope
Finite lower bounds only; no optimality claimed; independent of the asymptotic question t4(n) = o(n²). External baseline provenance was not re-fetched by the auditor.
