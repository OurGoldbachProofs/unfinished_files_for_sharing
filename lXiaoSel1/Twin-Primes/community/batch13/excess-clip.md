# Clipping the conditional score before projecting its variance

**Paper deduction.** Use [R46 low-omega §§1,4](../../round46/repository/low-omega.md), [reciprocal §4](../../round46/repository/reciprocal.md) and [one-pool §§1–3](../../round45/lead/one-pool.md) as inputs. Replace the condition \(n>12.10(K-1)\) in low-omega by
\[
                     n>10.49(K-1),\qquad n\ge K+1 .                     \tag{1}
\]
Here K is still the undetermined external band count. Keep the same conclusion, including the variant without an auxiliary prime. This is not a numerical evaluation of n.

## 1. The excess is paid by a rectangle

With the notation there, fix the complete small residue pattern and one macro class. The normalized prime score F averages over q alone, with factor \(L/S_W\). Its mean tends to \(D=1/(1+\gamma)\). Write \(k=2/d\) for the rectangle price, \(R_0\) for the fixed small-prime cutoff, and \(z=L_i\mathbb E_{t_i} F/L\), \(L_i=\log(XY_i)\). All averages refer to the original uniform prime classes. Pointwise \(0\le F\le4+o(1)\) by the q-only sieve; the k bound does **not** follow pointwise.

For any i freeze the outside coordinates. On the free small axis take the selector
\[
                        U=\{t_i:F>k\}
\]
and on the q axis take the entire cell. This is allowed: F already averaged over all q, so U is an ordinary subset of the small cell and is independent of which q is tested. The arbitrary-selector rectangle bound, uniform in the frozen data, gives
\[
 \mathbb E_{t_i}(F-k)_+
   =\mathbb E_{t_i} 1_U F-k\Pr(U)
   \le \frac{L}{L_i} k(\Pr(U)+1/(R_0-2))-k\Pr(U)+o(1)
   \le k/(R_0-2)+o(1) .
\]
Consequently
\[
                  \mathbb E F^2\le kD+4k/(R_0-2)+o(1),                 \tag{2}
\]
by \(F^2\le k F+(4+o(1))(F-k)_+\). This clips only the bound on the integrated second moment, not the arithmetic statistic used by the conditional-mean theorem. In particular we need no new distribution theorem for a nonlinear clipping of F.

## 2. Transfer

Apply the orthogonal decomposition in [low-omega (2)](../../round46/repository/low-omega.md) to the unmodified F, at each fixed small residue pattern and macro class. Conditional averages over K small axes cost \(o(1)\) in squared norm by the original estimate and the pointwise 4. Hence, averaging over the free i and subsequently over classes,
\[
  \mathbb E z^2\le D^2+\frac{K-1}{n}
          \left(kD-D^2+\frac{4k}{R_0-2}\right)+o(1).                  \tag{3}
\]
The opposite lower bound under negligible mixed vertices is unchanged. By [SQ](second-price.md) or [the independent certificate](../../round46/repository/low-omega.md), after letting fixed tolerances be arbitrarily small it is
\[
                 k C_* D+\frac{k^2}4(1/4-C_*).
\]
At the limiting values \(D=1,\ k=18/5\) the excess over 1 is larger than .247967, whereas \((k-1)/10.49<.24786\); see [cc_check.py](cc_check.py). The gap is strict. Choose the auxiliary exponent sufficiently small and positive (or omit the auxiliary axis), then d near the admissible upper endpoint, then \(R_0\) sufficiently large and the mixing threshold sufficiently small, and only then take X large with n fixed. The same contradiction and extraction hold. The larger exponent \(1/12\) from a different choice of parameters must not be combined with (1) without a new calculation.

For comparison only, **if** an independent analytic rectangle input permits \(k\to16/5,\ D\to1\) with all other hypotheses unchanged, the identical computation yields \(n>5.26(K-1)\) in place of (1). This last substitution is algebra, not an assertion of that analytic input.
