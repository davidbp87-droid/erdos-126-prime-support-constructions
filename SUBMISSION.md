# Submission — Erdős Problem #126 (partial: explicit g(s) lower bounds, s = 8..17)

**Claim.** For Erdős Problem #126 (f(n) = minimum number of distinct prime
factors of pairwise sums of an n-element set; $250 prize; now recorded
Proved (Lean), database updated 2026-09-03, with a 2026 quantitative proof
n ≤ 3r²), explicit finite constructions give, for g(s) = largest |A| whose
pairwise sums use at most s primes:
g(8) ≥ 14, g(9) ≥ 15, g(10) ≥ 17, g(11) ≥ 20, g(12) ≥ 21, g(13) ≥ 23,
g(14) ≥ 26, g(15) ≥ 28, g(16) ≥ 31, g(17) ≥ 32.
Equivalently f(15) ≤ 9, f(17) ≤ 10, f(20) ≤ 11, f(23) ≤ 13, f(26) ≤ 14,
f(28) ≤ 15, f(31) ≤ 16, f(32) ≤ 17. Finite partial result only; not a
solution and no prize claim. Witnessing sets are in `certificates.json`,
each with pairwise-sum prime support exactly the first s primes.

**Method.** Maximum-clique local search (randomised greedy + 1-for-2 swaps
+ perturbation/refill, deterministic seeds, `nice -n 10`) on the graph
a ~ b iff a+b is smooth over the first s primes, vertices 1..M,
M = 400..1400.

**Verification.** Independent trial-division factorisation of all pairwise
sums (`verify.py`) confirms each support; 27 of 30 perturbed negative
controls are rejected (3 perturbations remain genuinely valid); clean-copy
`./run.sh` reproduction passed before publication.

**Prior record / December disclosure.** Erdős Problem a Day working report
27 July 2026: N(2) = 4, f(14) ≤ 8, f(21) ≤ 12 (our s = 8, 12 rows match,
not new). December 2026 scout/audit (10 Dec 2026): bounded-height
g_N(k) ≥ 2,4,5,6,8,10,11 for k = 1..7, exact f(1..4) = 0,1,2,2.
Searches 2026-12-26 (OEIS incl. keyword/description search — no g(s)/f(n)
sequence located; Zenodo/DataCite; Erdős Problem a Day submissions;
December 2026 claims) found no explicit table for s ≥ 9. Dated search,
not a priority proof; the problem is solved in substance and not untouched.

**Repository.** https://github.com/davidbp87-droid/erdos-126-prime-support-constructions
(code, certificates, logs, `./run.sh`).

**Authorship / AI disclosure.** Signed David Balsa <davidbp87@gmail.com>.
Publication consent: yes. The work was carried out by an AI agent
(Muse (Meta) Spark 1.3) at David Balsa's direction; he authorised it and
its publication but has not personally checked the mathematics. Not human
peer reviewed.
