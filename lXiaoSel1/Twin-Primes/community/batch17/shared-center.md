# Shared center · One fresh prime can serve many different two-position changes

**Status.** Local paper deduction, with the printed Hughes preprint as an input, not an independent verification of that input. This strengthens the compatibility of witnesses, not the number of prime pairs at gap two. It asks for **separate** replacements, not a product changing all the indicated positions at once.

## 1. Setting and result

Use the [previous sample](../batch16/two-metrics.md) and its [local correction](../batch16/many-moduli.md). To recall it, let \(L=\log X\), \(Y_j=\exp(16^{j-1}L^{1/m})\), \(B=X^{1/3}\). Draw independent uniform primes
\[
  t_j\in(Y_j,(1+.01/m)Y_j]\quad(1\le j\le m),\quad
  b\in(B,1.05B],\quad h\in(X,1.1X],\qquad a=\prod_jt_j.
\]
Take \(X\to\infty\) through integers with m fixed, then \(m\to\infty\). In particular \(o_m(1)\) refers to the first limit. Set \(N_\pm=6abh\pm1\), \(F_\pm=1_{\mathbb P}(N_\pm)\log N_\pm\) and
\[
 V=1_{(N_+N_-,Q)=1},\quad D=3\prod_{p>3}(1-(p-1)^{-2}),\quad
 G=\prod_{p\mid Q,p>3}\frac{p-1}{p-2},\quad
 P_Q=\prod_{p\mid Q,p>3}\frac{p-3}{p-1}.
\]
Products here and below use prime p. We have \(D\ge9/4,\ 2/3\le P_QG^2\le1\). For a sufficiently small fixed \(A>0\), use any deterministic \(1\le Q\le L^A\), \(J=\lceil L^A\rceil,\ H=J\varphi(Q)\). For each j divide \((0,\log(1+.01/m)]\) into J equal parts, open on the left and closed on the right. The cell of \(t_j\) specifies both its residue modulo Q and the part containing \(\log(t_j/Y_j)\). Only unit residues occur. With \(n_j\) the number of available primes in its whole interval, every cell contains between \(n_j/(2H)\) and \(2n_j/H\) primes for X sufficiently large at fixed m. This follows by the ordinary prime estimate from [§4 there](../batch16/two-metrics.md) with no exclusion: length comparable to \(.01Y_j/(mJ)\), single modulus Q, any fixed log-power precision, \(1\le t_j/Y_j\le1.01\).

Start at a uniform record with **true** \(N_-\) prime and \(V=1\). The fraction of such records before conditioning is \((1+o_m(1))DP_QG/\log(6BX\prod_jY_j)\). The following assertions hold for every fixed \(\varepsilon>0\), all sufficiently large m, and then sufficiently large X:

* Prescribe any center i and any set R of d other positions, with \(d\ge d_\varepsilon\) for an absolute finite \(d_\varepsilon\). Except on an \(\varepsilon\)-fraction of the starts, at least a fraction \(1-\varepsilon\) of the **other** choices \(t_i'\) in the same cell have the following property.
* For this **single** \(t_i'\), each sign separately has at least \(c_\varepsilon d\) partners \(j\in R\), each with at least
\[
                         \frac{G n_j}{32HL}                              \tag{1}
\]
  new primes \(t_j'\ne t_j\) in the original cell of j giving prime
  \(6bh\,a(t_i'/t_i)(t_j'/t_j)\pm1\). Here \(c_\varepsilon>0\) is independent of m,X. The two lists of partners can differ. One can prescribe a fixed finite number of sets R by splitting the failure allowance; no simultaneous conclusion over all subsets is needed.

Only the center and this partner move in each new record. The change in \(\log a\) is at most \(2\log(1+.01/m)/J\). Relative to the starting prime p a new plus prime \(p'\) has
\[
  p'-p=2+6bhc(t_i't_j'-t_it_j),\qquad c=a/(t_it_j);
\]
the correction is a **nonzero** multiple of \(6bhcQ\). Factorization distinguishes the different choices and prevents equality at the original product. One may take Q the lcm of the integers up to \(\lfloor A\log L/2\rfloor\), using the prime number theorem. Unlike the [previous paired estimate](../batch16/many-moduli.md), these are separate congruences and separate short intervals on **both individual primes**, not just on their product. The price is that A is small.

## 2. Independent cell projections; order of the constants

Let \(P_j\) average exactly over the primes in the **current cell** in slot j, with all other values fixed. These commuting orthogonal projections preserve V. Write \(P_S=\prod_{j\in S}P_j\). For a sign let \(f=V(F_\pm-DG)\). There is a fixed K with, on the unconditioned sample,
\[
     \limsup_X\max_j\|P_j f\|_2^2\le C,\qquad
     \max_{|S|=K}\|P_S f\|_2^2=o_m(1) .                                \tag{2}
\]
Here and throughout this proof C may increase but stays independent of m. We record why neither estimate follows just by formally replacing a common frequency by separate frequencies.

First take precision \(R_0=100\) in [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), with the shift signs and all other parameters as in [batch16 §2](../batch16/two-metrics.md). Enlarge the slot number K to at least 3 if needed. **Then** take \(0<A<1/(K+1)\). Take the model cutoff \(w=(\log(6BX\prod_jY_j))^{B_0}\) with \(B_0>10\) larger than the printed requirement. Only after this choose m large, so all the bands exist as in that calculation. Let \(W_\pm=\Lambda_w(N_\pm)\).

For a fixed K-set of slots S and one specified cell on each such slot, the unrestricted mean of
\[
                 1_{\text{specified cells}}V(F_\pm-W_\pm)
\]
against any bounded complementary coefficient of modulus at most one is \(O_m(L^{3-R_0})\). Each cell indicator is an individual prime coefficient. V depends on the outside record and the chosen residues. The complementary integer \(6bh\prod_{j\notin S}t_j\) recovers all those outside coordinates by factorization, so it can carry both V and the arbitrary coefficient. The normalizing cost \(L^3\), fixed m band eligibility and removal of higher prime powers are exactly as for (4)–(5) there. If the original number of slots was smaller, keep only that many free; indicators on the rest go in the complementary coefficient. Maximizing one phase per outside record separately on each specified tuple of cells and then summing gives
\[
 \|P_S[V(F_\pm-W_\pm)]\|_1\ll_m H^K L^{3-R_0}.
\]
This is an L¹ norm with **cell masses included**; no division cost is due. The row averages are \(O(L)\) pointwise, and \(H^K\le2^KL^{2AK}\), so their squared norm vanishes. The model mean is treated in one slot. On every allowed cell [batch16 many-moduli §2](../batch16/many-moduli.md) gives
\[
       P_j W_\pm=DG+O(G/w)+O_m(H L^{-R_0}),
\]
using the lower cell mass and the fixed-m maximal prime Bombieri–Vinogradov bound there. Hence its projected error tends to zero also on S by contraction. This proves the second estimate in (2).

For the first, expanding \(\|P_j(VF_\pm)\|_2^2\) gives two copies of the j-th prime with kernel \(1_{\rm same\ cell}/\mu_C\) (cell mass \(\mu_C\)). This is at most \(2H\) times the indicator of the same residue and log distance at most \(1/(mL^A)\). All terms are nonnegative. Thus the same three-root upper sieve, the single-prime progression sum and the equal-prime removal in [batch16 many-moduli §3](../batch16/many-moduli.md) apply unchanged, up to an absolute factor. At odd primes \(p>3\) dividing Q the opposite-sign exclusion in V is essential to restore the third root. The squared norm of \(DGV\) is bounded since \(\mathbb E V=P_Q+o_m(P_Q)\) and \(P_QG^2\le1\). This proves (2).

## 3. A star of alternatives, not independent pair witnesses

For \(i\notin R\), use [ST (3)](../batch16/finite-interfaces.md) with (2). To justify the application one may condition first on all cell labels and on b,h, and integrate the resulting nonnegative squared component masses. For every j we get
\[
 \sum_{l\ne j}\|P_l P_j f\|_2^2
 \le (K-2)\|P_j f\|_2^2+\sum_{|S|=K,\ j\in S}\|P_S f\|_2^2\le C+o_m(1).
\]
The order of limits matters in absorbing the finite sum. Commutativity and idempotence now give a different use of this bound:
\[
  \left\|d^{-1}\sum_{j\in R}P_j f\right\|_2^2
    =d^{-2}\sum_{j,l\in R}\|P_jP_l f\|_2^2\le C/d+o_m(1).            \tag{3}
\]
In particular arbitrary predetermined signs can also be used on the *summands* in this inequality. It does not assert that the squared errors on individual lines are small.

Condition just on \(V=1\); write \(\mathbb E_V\) for this law and
\[
   Z_{j,\pm}=P_j F_\pm/(DG),\qquad \bar Z_\pm=d^{-1}\sum_{j\in R} Z_{j,\pm}.
\]
By \(P_QG^2\ge2/3\), (2) and (3) imply, for each sign,
\[
    \mathbb E_V|\bar Z_\pm-1|^2\le C/d+o_m(1),
       \qquad \mathbb E_V d^{-1}\sum_{j\in R} Z_{j,\pm}^2\le C+o_m(1).
                                                                  \tag{4}
\]
Now condition on the actual initial prime and redraw position i uniformly within its cell, temporarily allowing equality. Relative to the V-law the new record has density
\[
            \frac{P_i1_{\mathbb P}(N_-)}
                 {\mathbb E_V 1_{\mathbb P}(N_-)} .
\]
Indeed the cell projection is self-adjoint for that law. This density has uniformly bounded second moment by (2), the initial frequency, and \(\log N_-=\log(6BX\prod_jY_j)+O(1)\). The frequency is evaluated **before** the redraw; it does not require the new center alone to give a prime. The probability of drawing \(t_i'=t_i\) is at most \(2H/n_i=o_m(1)\).

By Chebyshev and Markov in (4), outside a set of V-probability \(O(1/d+1/M)+o_m(1)\) we have both \(\bar Z_\pm\ge3/4\) and both mean squares at most M. By Cauchy this set of exceptions costs only \(O(d^{-1/2}+M^{-1/2})+o_m(1)\) for the redrawn center with its true anchor. On its complement at least \(d/(4M)\) entries in each row exceed \(1/4\): the others supply at most \(1/4\) of the total per position and apply Cauchy to the rest. Each such j has mean \(P_j F_\pm>DG/4\), so its count of primes is at least \(DG n_j/(16HL)\) by the lower cell size and \(\log N_\pm\le 2L\). Removing one unchanged j-th entry still gives (1) for sufficiently large X. Choose M and \(d_\varepsilon\) so the exception bound is less than \(\varepsilon^2\), with room to remove the unchanged center, and apply Markov over the starting primes. This proves §1.

An alternative reading fixes any deterministic growing sets R, however slowly their sizes increase. The first means in (4) then tend to one also in probability under the redrawn law. But the second estimate only gives bounded costs, not that the costs fall below a specific numerical overlap threshold.

## 4. A distinct missing step

For the **same partner** to support both signs using possibly different values of its new prime, one needs simultaneous large entries of the two rows in §3. At a redrawn record with \(\bar Z_\pm\ge3/4\) put \(x_j=Z_{j,+}/\bar Z_+\) and \(y_j=Z_{j,-}/\bar Z_-\). In [JO](finite-interfaces.md) take \(\lambda=1/3\). Then a strict overlap gives (1) for both signs at that j. For example with \(h=\lfloor d/10\rfloor,\ \rho=0\), the minimum subject to at most h overlaps is at least
\[
           \frac49\left(\frac{4d}{d+h}-2\right)\ge\frac8{11}
\]
by convexity of reciprocals. A strict upper bound below this level, on a positive fraction of redrawn records, would suffice there. This is a sufficient route, not a proven upper bound. Even without such a bound, other arguments could detect overlaps. The [separate research question](shared-partner.md) fixes the exact event.
