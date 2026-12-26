# Erdős Problem #126 — explicit prime-support constructions, g(s) lower bounds for s = 8..17

**Outcome class: finite partial result.** Erdős Problem #126 asks whether
f(n)/log n → ∞, where f(n) is the minimum, over n-element sets A of positive
integers, of the number of distinct primes dividing some pairwise sum a+b
(a ≠ b). The problem carried a $250 prize and is now recorded **Proved
(Lean)** (database updated 2026-09-03; a 2026 quantitative proof gives
n ≤ 3r² for positive sets with prime-support size r, hence f(n) ≫ √n).
This package does **not** solve #126 and claims no prize. It gives explicit
finite constructions: writing g(s) for the largest |A| whose pairwise sums
use at most s primes, we certify

| s | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|----|----|----|----|----|----|----|----|----|
| g(s) ≥ | 14 | 15 | 17 | 20 | 21 | 23 | 26 | 28 | 31 | 32 |

equivalently f(15) ≤ 9, f(17) ≤ 10, f(20) ≤ 11, f(23) ≤ 13, f(26) ≤ 14,
f(28) ≤ 15, f(31) ≤ 16, f(32) ≤ 17 (and f(14) ≤ 8, f(21) ≤ 12, already
known). The witnessing sets A are in `certificates.json`; in every case the
prime support of the pairwise sums is *exactly* the first s primes
(verified by independent trial-division factorisation in `verify.py`).

## Prior record and novelty caveat (searches dated 2026-12-26)

- Erdős Problem a Day working report (27 July 2026): N(2) = 4 exactly
  (A = {1,7,17,47}, support {2,3}), explicit f(14) ≤ 8 and f(21) ≤ 12.
  Our s = 8 and s = 12 rows match those values; they are included for
  completeness, not claimed as new.
- December 2026 scout/audit pages (compiled 10 December 2026) report
  bounded-height exact values g_N(k) ≥ 2, 4, 5, 6, 8, 10, 11 for
  k = 1..7 (S = first k primes), and exact small values f(1)=0, f(2)=1,
  f(3)=2, f(4)=2. No table for s ≥ 9 was located there.
- The interval construction A = {1, …, ⌊(p_{s+1}−1)/2⌋} gives only
  g(14) ≥ 23 and g(17) ≥ 30, below our 26 and 32.
- Searches on 2026-12-26 (OEIS by description/keywords — no sequence for
  g(s) or exact f(n) located, consistent with the December audit's negative
  OEIS check; Zenodo/DataCite; Erdős Problem a Day #126 page and
  submissions; December 2026 claims) found no explicit table beyond
  f(14) ≤ 8 / f(21) ≤ 12. This is a dated search, not a priority proof.
  The problem is not untouched: it is solved in substance (see above).

## Method

For each s, form the graph on vertices {1, …, M} (M = 400..1400) with
a ~ b iff a+b is smooth over the first s primes; a clique is exactly a set
A with pairwise-sum support inside the first s primes. `search126.py` runs
randomised greedy clique construction plus local improvement (add any
candidate, 1-for-2 swaps, random-drop perturbation and refill), seeded
deterministically, about 12 s per s under `nice -n 10`. The certificates
are the sets themselves; no optimality is claimed.

## Verification

- `verify.py` (independent of the search): factorises every pairwise sum
  by trial division and checks the support equals the first s primes.
- Negative controls: 30 perturbed sets (element +1, appended large prime
  element, last element +2); 27 are rejected by the same check (the other
  3 perturbations happen to remain valid certificates, as expected since
  the check is exact, not a hash).
- `./run.sh` reruns the verifier; `FULL=1 ./run.sh` reruns the search.
- Clean-copy reproduction was performed before publication (see
  SUBMISSION.md).

## Authorship / AI disclosure

Signed David Balsa <davidbp87@gmail.com>. Publication consent: yes.
The work was carried out by an AI agent (Muse (Meta) Spark 1.3) at David
Balsa's direction; he authorised it and its publication but has not
personally checked the mathematics. Not human peer reviewed.
