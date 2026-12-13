# R22 · A different first-prime distribution test for each actual reverse-input box

**Paper upper, two alternatives.** We improve a single step of [sliding](../../round21/lead/sliding.md), in either orientation. Let \(J=T_{.154}(1-k/2)_+\) and \(E=T_{.154}(k-2)_+/2\) use the **old fixed** mark band \((.154,.260]\). Let B be a **different** moving correction from either line below:
\[
 t(u)=\max(.6-u,\min((1-u)/2,1-5u/2)),\qquad
 B=T_h-T_a+\sum_{p\mid n,\ a<u=\log_Xp\le h}T_{\rho(u)}(n/p).
\]
Here \(T_s\) means the least prime factor exceeds \(X^s\). All brackets have the normalization of [joint](../../round21/lead/joint.md). We prove
\[
 \limsup\bigl(\langle J-E,B\rangle-3.09276\,m(B)\bigr)\le-\Delta,
 \qquad
 \begin{array}{c|ccc|c}
 &a&h&\rho(u)&\Delta\\\hline
 \text{original}&1/7&.250&5t(u)/16& .012681412223317\\
 \text{raised}&12/85&.260&4t(u)/13& .0146754442848735
 \end{array}                                                        \tag{1}
\]
Here \(m(B)\) denotes ordinary limiting mass in \(X/L\) units. A fixed smooth cutoff of integral one can also be used. In particular, for \(I=P+F\),
\[
 \limsup\langle I,B\rangle\le 3.09276\,m(B)-\Delta+
              \limsup\langle E,B\rangle-\liminf\langle J-I,B\rangle . \tag{2}
\]
The genuine reverse debits of [double-refund](../../round21/repository/double-refund.md) are compatible when applied to their own support. The chosen W majorant of \(J-E\) is now allowed to **depend on the actual B input**; we claim no common polynomial transfer with itself.

## 1. True marked coordinates

In both cases \(\rho(a)=a,\ \rho(u)<a\) for \(u>a\). Off repeated factors the B weight is exactly the number of primes p of exponent u in \((a,h]\) with
\[
                        \rho(u)<r<u,\qquad r=\log_X P^-(n).
\]
This is the nonminimal-mark identity of [double-refund §2](../../round21/repository/double-refund.md): if the input survives a and fails h exactly the least mark is canceled; if it fails a only actual nonleast marks can contribute; above h nothing contributes. All affected inputs have boundedly many primes above a fixed power and repetitions cost \(o(H)\).

Such a marked copy has mass element
\[
                 \omega\big((1-u-r)/r\big)\frac{du\,dr}{u r^2}.
\]
Indeed the marked and least primes give \(du/u,dr/r\), and the remaining product of exponent \(1-u-r\) has all primes above r. Use the Buchstab recurrence of [sliding §3](../../round21/lead/sliding.md). The argument of \(\omega\) exceeds 1 even at \(u=r=.260\). No factor for arbitrary pairs or ordering is needed. We only take a lower bound on this density for the additional savings.

Use true prime-product cells with the marked and least factors specified by their positions. Each input admits the old transfer: a single factor of exponent \(\le .26\) is an SW axis. It also admits SW exponents \(u,r,u+r\) by the product proof in [R17 §1](../../round17/repository/product-refund.md). The input box can be cut by any of the finitely many grid comparisons below. Work at fixed slack on compact subcells, decompose the ordered actual prime products in small multiplicative boxes, freeze routing per occupied dyadic tuple, separate the crossed order and prefix cuts and handle the small weight just as in [CI §3](../../round20/sieve/CI-folded.md). The full actual input has a fixed positive least exponent, so the principal coprimality replacement is negligible. Repeated or boundary cells can be omitted at the precision there. The cell and slack limits are taken after the distribution estimates. All places using the old W on a subset of input cells retain its pointwise majorization.

## 2. Two options for a whole block of first prices

The counterparty tested against B has the [R16](../../round16/lead/folded-upper.md) first-prime expansion of the signed upper on \(J-E=T_{.154}(1-k/2)\). At exponent v the price is 1 through .154 and \(1/2\) thereafter through .260. Write
\[
 R(s)=\min(1-s,.4+.6s),\quad
 d_0(v)=\max(.6,\min((1+v)/2,1-3v/2)),\quad c=\min(.154,v).
\]
The old initial cost is the positive constant term minus the weighted lower tests at residual level \(d_0-v\) and cutoff c. Split v into blocks of width \(1/200\); each contains 15 full first cells from the old R16 two/three-position grid and 7 from the [fourth grid](../../round20/correlation/fourth.md). These are all sums conditional on the first selected prime, even where there are many eligible primes in the tested integer.

* Option O: use all old improvements inside a block. Its guaranteed gain \(A_j\) over the initial cost is the sum of the three directed amounts in that block. This is valid on every B box by the old medium-axis transfer.
* Option N: in a block with \(v\ge .125\), revert every branch to the **initial** polynomial and change the first-prime total level to
\[
                   d=\max\{d_0,R(u+r),R(u+v),R(r+v)\}.
\]
One can refine into arbitrarily small compact subcells or take conservative constant levels in the prescribed cells. At unchanged levels we retain the old initial choice. The comparison is against the exact **negative survival indicators**, not a pointwise ordering of two sieve polynomials.

To pay \(R(u+r)>.6\), take SW exponent \(\sigma=u+r\in(1/3,.4)\), put the first prime v into slot one, and use the remaining capacities \(\sigma-v,d-\sigma\) in slots one and two. To pay \(R(\sigma+v)>.6\), \(\sigma=u\) or r, use v in slot three and capacities \(\sigma,d-\sigma-v\) in slots one and two. In either case with \(z=0\) or v the two nontrivial exponent tests are \(d+\sigma+z\le1,\ 5d-3(\sigma+z)\le2\). Both free capacities are positive and \(d-v\ge .34>2c\), so the entire residual **lower** tuple passes square prefixes, starting at the first and using the even cubics thereafter. The two-slot greedy proof, small label in slot one, and strict slack are exactly [R17 §2](../../round17/repository/product-refund.md). The main multiplier after each retained first prime is thus
\[
                G(d-v,c)=\frac{2}{d-v}\log\frac{d-v-c}{c}
\]
because \(2<(d-v)/c\le4\) for \(.125\le v\le.260\). Use the usual first-failure equality on the initial test, as in R16. The gain \(N_j(u,r)\) is the integral of the difference of these G values times price and \(dv/v\).

For each input cell and each block, **choose just one** of O and N. With directed lower certificates \(A_j,N_j\) the new certificate is \(\max(A_j,N_j)\), i.e. above the old **published lower sum** one can add only \((N_j-A_j)_+\). We make no comparison with the unknown excess of the exact old gain over its lower certificate. The sign preservation works because each first branch of the indicator expansion admits either replacement independently. The old rounded 3.09276 already bounds the initial coefficient minus the old lower sum. The actual \(J-I\) is not included in either gain: both upper tests still majorize \(J-E\) pointwise.

## 3. Integer certificate

Run **py -3 -B old_buckets.py**, then **py -3 -B adaptive_cluster.py** in this directory. Both require NumPy, assertions enabled.

1. [old_buckets.py](../../round25/repository/old_buckets.py) replays the original two grids and checks all 52 price blocks against the constants used in [adaptive_cluster.py](adaptive_cluster.py). Old gains in \(2\cdot10^{15}\) units sum to 62299609820544 and 10829782087419 for the first and second script components. The half price is already included.
2. Set \(V=6000\). Work in elementary cells of width \(1/V\) in each of \(u,r,v\), rejecting boundary cells of the B conditions. The levels have integer units \(1/(10V)\). Lower-bound each R alternative by the minimum of its two separate affine lower bounds, and bound the old \(d_0\) above over each cell. Compute only the positive improvement. For constant bracketing levels, the G difference is smallest at the **left** v: its integrand in total level p is
\[
 \frac2{(p-v)^2}\left\{\frac{s}{s-1}-\log(s-1)\right\},\qquad s=(p-v)/c.
\]
The braces are positive and decreasing in s through 4, and s decreases with v. The upper envelope for \(d_0\) never exceeds .625 here because the .25 corner is a v-grid endpoint. The price discontinuity .154 is also a grid endpoint. Every harmonic v denominator uses the right endpoint.
3. For \(z=d-v\) use \(x=(z-2c)/z\in[0,1/2]\) and \(\log((z-c)/c)=2\sum_{j\ge0}x^{2j+1}/(2j+1)\). The 22 terms use floor at scale \(10^9\); propagated error per power in these units is below \(4/3\), so adding 128 units covers all divisions and the geometric tail. The maximum power update numerator is at most \(10^9(5V)^2\), and the G conversion uses at most \(20V(2\cdot10^9+128)\), both signed-64 safe. Entries round down before summing 30 v cells and scaling to the same units as the old blocks.
4. On input indices i,j use \(s_-=(V-i-j-2)/(j+1),\ s_+=(V-i-j)/j\). For \(\omega(s)\) take the larger of \(1/2\) and a lower bound on \(\Omega(s_-)/s_+\), where \(\Omega(s)=s\omega(s)\) is increasing. Indeed the Buchstab equation gives the half lower bound on each successive unit interval. At grid \(1/N=1/20000\) store \(\Omega\) down to units of \(10^{-8}\), initially 1 through 2; on a delayed cell \([(k-1)/N,k/N]\) the lower increment is the left stored value divided by k and rounded down. With this lower estimate w each input box contributes at least
\[
     \frac{V w}{(i+1)(j+1)^2}\sum_\ell(N_\ell-A_\ell)_+ .
\]
The final multiplication and accumulation use Python integers. All strategy decisions can be frozen on finite input and price cells before taking any limit. The 262798 original and 321927 raised input cells give lower numerators 25362824446634 and 29350888569747, respectively, in units of \(1/(2\cdot10^{15})\). This proves (1). This is an additional saving on a real cost, not a parity-ratio estimate.
