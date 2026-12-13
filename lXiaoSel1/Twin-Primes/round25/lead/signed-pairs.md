# R25 · A signed comparison and the ordered overlap at the original shift

**Scope.** Paper estimates on actual integers using the R24 inputs including Pascadi v2 Prop. 4.4. No substitute shift, density model or Hughes estimate is used. No new upper bound on the actual fraction of disagreeing parity, or unconditional positive twin count, follows.

Let \(Y_h(m)=1_{P^-(m)>X^h}\) and take \(H,[\, ,\,],m_X\) and the nonnegative smooth weight as in [R24](../../round24/lead/rough-pairs.md). For each fixed column the following holds, also for the sharp dyad by minorization:
\[
\begin{array}{c|rrrrrr}
 h&1/3&.350&.355&.357&.359&.35918\\
 \hline
 \liminf [Y_h,Y_h]>&.69408&.24398&.11093&.05795&.00510&.000353 .
\end{array}                                                     \tag{1}
\]
Both integers have at most two prime factors counting multiplicity if \(h>1/3\). The estimates do not say that either endpoint is prime.

## 1. The half-price test

Put \(a=.144,\ b=.266,\ T=Y_a\), let k count the distinct prime divisors in \((X^a,X^b]\), and put
\[
 K=T(1-k/2),\qquad E=T(k/2-1)_+,\qquad J=K+E.
\]
Use [CI §§2–3](../../round20/sieve/CI-folded.md), including its [fourth-position test B](../../round20/correlation/fourth.md), with these cutoffs. The signed weight W equals K on T and majorizes K elsewhere. To be explicit, the first downward label of exponent v has price one below a, half above a, and cutoff \(\min(v,a)\) for the remaining descending labels. Its negative tail has total level
\(d_0(v)=\max(.6,\min((1+v)/2,1-3v/2))\)
before the fixed slack. Write \(t(v)=d_0(v)-v\). Apply the same second-, third- and fourth-position replacements **only** on the strict interior cells of [price.py](price.py).

The parameter checks of [unit price §1](../../round21/correlation/unit-price.md) still apply: \(a<.2,\ b<4/15\), and the whole marked range has
\[
           2a<1/3<.335\le t(v)\le .456<4a .
\]
The .2 interface can first be covered by a shrinking detached strip as in CI. The improved total levels still do not exceed \(5/8\); the improved detached product has exponent strictly between .2 and \(4/15\), with remaining capacity \(>1/3\). This last inequality is needed for the two long axes in the genuine input. The gain tests in the code impose the required square-prefix inequalities on any intervening label; the fourth test is restricted to interior branches already present at level .6. The half price does not affect these supports. In the ordered auxiliary limits (X first, small-presieve accuracy next, fixed slack to zero, then the mesh and strip limits), CI §3 thus gives
\[
 [W,F]=[F,W]=g_Xm_X(F)+\mathrm{err},\qquad g_X=m_X(W),\quad F=W,Y_h,E.
\]
Here and below two such equalities abbreviate two separate estimates. As before W as input is a finite linear combination of genuine ordered factor cells at each fixed presieve cutoff, and the two long prime case uses the [HB3 argument](../../round19/lead/balanced-axis.md). No general correlation of two arbitrary divisor sequences above square-root level is invoked.

## 2. Directed inputs

Since \(3<.6/a<5\), the unreplaced coefficient is
\[
 g_0=\frac{10}3\left(1+\int_1^{.6/a-2}\frac{\log z}{1+z}\,dz\right)
       -\int_a^b\frac{\log((t(v)-a)/a)}{v\,t(v)}\,dv .
\]
The equality of the limiting coefficient before the changes, as opposed to an upper estimate, is the ordered first-failure calculation of R16. The normalizations and grid tests are as in [unit price §3](../../round21/correlation/unit-price.md). On the second/third grid the first coordinate boundary a is on the grid, and on the fourth grid the cell indexed by the floor of \(1400a\) is omitted; the second cutoff and the last marked endpoint are rounded down. We discard only nonnegative gains. With a half price on marked cells, the program gives
\[
 g_0<3.065732907,\quad \Delta_{23}\ge .023952046761086,\quad
 \Delta_4\ge .0050287907699025,\quad \limsup g_X\le G:=3.036753.
\]
For the mass \(e=\lim m_X(E)\), use the same ordered convolution recurrence with weights \((k-2)_+/2\). There are at most six factors since \(7a>1\), and on a paying configuration at most two outside the mark band since \(3a+3b>1\). At endpoint 1 the last integral uses the exact cell boundaries. The script gives \(e<e_*:=.057778\).

## 3. The adverse overlap, counted once

Use the [two-label transfer](../repository/ordered-overlap.md) §2 and [prefix cover](../../community/batch05/prefix-cover.md) with its [application](../../community/batch05/prefix-debit.md). In increasing prime order, a row with k marks places successive increments of
\[
             s_{k,i}=\min\{(k/2-1)_+,\,i(i-1)/12\}
\]
at its i-th mark. Interleave the two lists; odd primes cannot be shared by two integers at distance two. At a mark with price \(s_{k,i}-s_{k,i-1}\), upper-bound the opposite prefix by \(j(j-1)/12\) when it has j marks so far. The sum dominates the increment telescoping to the desired product. Thus a genuine input axis u pays opposite pairs \(x<y<u\) with multiplier \(1/6\) per pair, retaining **only** this ordering on those two labels. For any fixed output y one uses the input mass of the remaining increments, not the full mass at the maximum. Each orientation uses the real input axis u on a fixed product cell. The two-label calculation uses remaining capacity \(t(y)-x\in[.069,.312]\) and the admissible upper price \(2/(t(y)-x)\); it does not require both labels to fit a single modulus slot.

The ordered tail calculation, with two orientations already included, gives
\[
                      \limsup [E,E]\le q_*=.016472681805 .
\]
This replaces the maximum-only upper bound and is **not** a further subtraction from it.

## 4. Closing only the rough-pair estimate

For \(Y=Y_h,\ R=W+E-Y\), we have \(R\ge J-Y\ge0\) since \(h\ge b\). R24 (4) gives
\[
 [Y,Y]= 2g_X(m_X(Y)-m_X(E))-g_X^2-[E,E]
       +[R,R]+[Y,E]+[E,Y]+\mathrm{err}.
\]
Using \(g_X\ge m_X(Y)-m_X(E)\) and dropping the three nonnegative terms gives
\[
   \liminf[Y,Y]\ge G\{2+2\log((1-h)/h)-2e_*-G\}-q_* .               \tag{2}
\]
This uses the elementary single mass for \(h\ge1/3\) in R24. check.py certifies (1) with the outward-rounded constants. At \(h=.36\) the same certificate gives **−.02127291** approximately: a deficit of this certificate, not a claim of a negative count or the size of a true arithmetic gap. The prime-pair question remains open even in the positive columns.

Reproduce in the project tree with Python 3 and NumPy (assertions enabled): run price.py and check.py here, and prefix-tail.py in community/batch05. All threshold decisions use integers or rational bounds. No inference uses a finite sample of actual primes.
