# R112 second computation lock: exact HB I/II interface

Read [R112 attack](attack.md) at SHA-256
6DA319F995090C75AB517F3FE1EA78A60FC13E6C85BE57DE373D5A2F84A72BDC.
Freeze its Section 3 and the Section 1 atom verbatim: same true p,q,r
box; exact left D_L=X^.4999/(pq), right D_R=min((3X)^(1/3),X^.55/r),
the fixed rho(u), exact I_D(v), U_I,U_II,S_I,S_II, and unchanged true
row weight 2 b_r W/H. Distinguish actual primes from U=Lambda/log.
No analytic nonnegative remainder was given; do not evaluate a volume.

Exact checks before any numerical inference:

1. For HB coefficient [3,-3,1] expand all ordered tuples of named legs.
   Take every 2<=v<=100 at fixed Z=10 and integer D in [1,floor(sqrt(v-1))]
   with D<=Z. Treat log primes as formal generators (via prime valuations),
   not doubles. Verify the I identity coefficient by coefficient, HB total,
   the II remainder, and the legality boundary D^2<v. Endpoints with
   D^2>=v are outside the argument, even if some toy ties happen to vanish.
2. At the frozen atom radii 10^-4, sum the original three right-leg
   exponents, intersect with the exact limiting s0 slice and r box, and
   check uniform Maynard margins including sigma=.55, then compute the
   actual worst corner on that atom. This verifies exponents, not SW.
3. To exercise the *sign*, choose X=2^56 **before** examining any shifted
   row. Take the smallest primes in each p,q,r box, where all exponent
   decisions except rho's transcendental Y can use integer powers. Prove
   Y<3 with directed elementary logs. Use deterministic CRT and trial
   division to find one plus witness (u has all prime divisors >D_L;
   both s factors >D_R) and one minus witness (u divisible by 3 and 5,
   only those primes <=D_L, with 15>D_L; both s factors >D_R).
   Fix the smaller factor of s to the smallest prime strictly greater
   than D_R, then scan the CRT residue over the whole dyad in increasing
   order until each sign is witnessed. Stop after one of each or report
   failure if absent. The factorization or shift may not be synthetic.
   This is an existence/sign falsifier, not a statistical sample. Do not
   extrapolate masses. For the originally held finite axes, optionally
   verify only what is witnessed, not an arbitrary price.

Keep this computation separate from the R111 .000618 gate and parent
price. No Lean, theorem-text acceptance, inbound packet reading, publishing,
or substitution of original short e for the two new D cutoffs.


**Finite activation extension.** The first fixed s1 search produced zero
CRT slots of either sign, not a counterexample. Keep X, p,q,r and both
sign predicates fixed. Test the first 4096 primes above D_R for s1,
in increasing order with no per-sign tuning. Preserve the zero result
for the first choice; stop with one witness each or report failure.
Separately run the same algebra on all tagged odd u rows at the prior
X=2^27/2^28 held axes even when u or s is composite or a prime power.
