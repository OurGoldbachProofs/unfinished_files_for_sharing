# R112 parameter and sample lock (before numerical runs)

Read R111 [attack-external01.md](../brainstorm-r111/attack-external01.md)
41C76456DD16D0E086BE8DC54519A4D8509005E0E2C6E5522FFC058BDF2B9BF9.
The author's displayed figures are known; no claim of blind tests.
Do not open any separate incoming user packets. Use +2 only for the
finite prime witness test, and retain exact \(b_r=\log r/\log(n+2)\).

Frozen validation inputs, as exact base-ten rationals:

* p=(.218,.220), q=(.238,.240), r=(.20,.25); m1=(.098,.100),
  m2=1-p-q-m1 at the limit (finite product slack kept separate).
* k=q+m1, ell=p, sigma=r+d, eps=.001; use all endpoint corners
  of the bounded independent variables. Compare old safe sigma=.550
  against the lower-edge, upper-edge, and inset-ceiling margins; explicitly
  treat sigma=.55125 as a supremum, not an allowed strict cap.
* Supplied product center: p=.219, q=.239, r=.225, left HB m1=(.049,.050),
  m2=(.110,.110,.111,.112), right d=(.108,.108,.108), s0=.451.
  Rectangular radii chosen before computation: p,q,m1 each .001,
  r=.025, either cap sigma or use independent d; test sigma off-slice
  and the whole Cartesian r,d box, not a correlated corner.
  Independently test that a .0005 common radius on the HB legs gives
  valid parameters only with any necessary product constraint stated.
* A_B and L_B are separate original true-axis prices. Use exact
  boundary constants and, separately, directed profile price tools
  from R111 [recompute111.py](../brainstorm-r111/recompute111.py)
  9D92C619020CF7FC31CBD2313559A6C06B16C15A771937F41DA964A3885EF072.
  Use 32 and held-out 25 subdivisions in each of the two p,q axes,
  no adaptation by amount of price improvement.
* Finite witness: X=2^23 and 2^24, enumerate every p,q in the stated
  box with true prime u in (X/(pq),2X/(pq)], factor n+2 exactly,
  without inferring shape or a sign from frequency. Classify no-r,
  r=s, proper powers, repeats across left factors, and strict r<s
  tags. Test non-power product equality and retaining an allowed r
  though outside an extra convenient axis cutoff .225 if witnessed.
  Test truncating right d to prime divisors only as a separately labeled
  issue: on a genuine held r<s, s is prime and indeed only d=1,s
  contribute before its HB expansion. A finite nonprime u toy or
  arbitrary d cannot count as a genuine lost semiprime tag.
* II×II undefined. Do not fill the gaps by borrowing a shape integral
  or equating the exactly zero prime-power cost to a true positive
  transfer. If a fully defined R112 box is later delivered, save the
  exact statement and its hash before computing; log any conflicts
  with this initial lock instead of choosing a favorable convention.

No tolerances for rational signs or factorization identities. No Lean,
external publication, purchase, or extrapolation from finite sample.


**Pre-run extension after the two empty-axis finite tests.** Both original
X cannot contain an admissible label pair (no prime in the p interval).
To exercise retention while keeping exactly the same box, use the
smallest following exponent ex>=25 for which both label intervals
contain a prime, plus its immediately following exponent. Before this
extension's shifted-row enumeration, the primality-only axis sweep
gave ex=27 and 28. Replace full sieve with a segmented left u-sieve
and factor each right m by trial primes through sqrt(2X+2). Retain the
empty results above; this fallback is not a new estimator or a
post-selected deletion rule.

