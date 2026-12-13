# R58b · Both true parities over the identical exterior record

**Status.** A local paper argument with proof-level changes to [Hughes v1](https://arxiv.org/html/2612.15815v1), notably the weighted test on *edges* in [R57 compact-registers](../../round57/repository/compact-registers.md). It does not follow just by substituting different parameters into the printed theorem. It does not certify the preprint. In contrast with [the elementary overlap](exterior-overlap.md), the alternatives compared here are **both actual prime samples**, with opposite signs.

## 1. Claim

Use the notation of [exterior-overlap](exterior-overlap.md): \(X,L=\log X,\ \ell=\log L,\ U=\exp(L^\alpha), Z=U^\rho\), fixed nonzero integer h, a reduced class \(a\bmod m\), \(m\le L^\tau,\ XL^{-\beta}\le H\le X\), and a uniform prime p in that class in \((X,X+H]\). We prove the following with fixed parameters:
\[
             1<\rho<\infty,\qquad 0<\alpha<\frac{\rho}{2\rho+1}.
\]
There is \(\delta>0\) depending on these parameters and h but independent of the allowed interval and class, such that
\[
 \limsup_X\ \sup_{f:\mathbb N^2\to\{-1,1\}}
 \Pr\{f(B(p-h),T(p-h))=\lambda(p-h)\}\le1-\delta.                    \tag{1}
\]
Here B records all prime factors through U, T all factors above Z, including multiplicities. The union of those records is encoded without loss by the integer \(c=BT\). The supremum allows a different function at each height. Randomization independent of the sample cannot beat it. The earlier explicit guess in [R57 sharp](../../round57/lead/sharp.md) still has success \(1/2+1/\rho-1/(2\rho^2)+o(1)\); we do not claim to identify the optimum.

In particular every fixed \(\rho>1\) is covered for \(0<\alpha\le 1/3\). The hidden count used in this proof can be very large and the guaranteed mass very small, both fixed as X grows. In particular this argument gives no positive lower bound for the hidden count zero on a specified visible record.

## 2. A grouped anchor transfer

Here \(x=X\). Fix real parameters
\[
 \alpha<\vartheta<1/2,\quad j>0,\quad
               j+\vartheta<r<1-\vartheta .
\]
Use \(J=\lfloor L^j\rfloor,\ R=\lceil L^r\rceil\) in the register proof. Given a fixed desired accuracy A we may take a sufficiently large fixed \(E_*=100(A+100)\), and take a sufficiently large fixed K and a nonempty proper subset \(\mathcal H\subset[K]\) of size s such that
\[
                        jK-rs>2E_* .                               \tag{2}
\]
Slot i consists of all primes in \((U^{u_i},U^{v_i}]\), \(1<u_i<v_i<\rho\), with **disjoint** intervals, fixed before X grows. We impose only
\[
                 \sum_{i\in\mathcal H}u_i>
                          \sum_{i\notin\mathcal H}v_i.              \tag{3}
\]
Narrow the intervals if necessary so \(v_i/u_i<2\). Then \(V_i=\sum_i'1/p\) (sum in slot i) is bounded above and away from zero by Mertens. Let \(\mathcal D\) be the resulting K-fold prime products. For fixed \(w=L^{B_2}\) (meaning fixed exponent, sufficiently large after A) put \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{l\le w}(1-1/l)^{-1}\). We use
\[
 \left|\sum_{\substack{d\in\mathcal D,\ c\ge1\\X<cd+h\le2X}}
         \xi(d)\gamma(c)(\Lambda-\Lambda_w)(cd+h)\right|
               \ll X L^{-A}                                         \tag{4}
\]
with arbitrary 1-bounded \(\gamma\) and multiplicative 1-bounded \(\xi\). Only such \(\xi\) is needed, so there is no need to appeal to an extension to tensor coefficients in this step.

**Details verifying (4).** Apply the proof of [R57 §§2–3](../../round57/repository/compact-registers.md) with the following changes. The minimum auxiliary cutoff, not necessarily the minimum selected slot, is \(\mathfrak f=\exp(L^\kappa)\), with
\(0<\kappa<\min(\alpha,r-j-\vartheta,(1-2\vartheta)/4)\) sufficiently small. All actual slots are above this cutoff, below \(\exp(L^\vartheta)\) for X large. Keep the first test from [Hughes §4](https://arxiv.org/html/2612.15815v1#S4) and use R57 (2) verbatim for proper, nonempty excitation sets; in particular use **all** excited primes in that CRT, not just those belonging to \(\mathcal H\). It has arbitrarily small fixed-log failure cost and Schur bound, by the same uniform-slope argument. For full excitation replace the largest slot in R57 by the anchoring **group** \(\mathcal H\). Write \(a_1=\sum_{i\in\mathcal H}u_i,\ a_2=\sum_{i\notin\mathcal H}v_i,\ \Delta=a_1-a_2>0\). In R57 (3) use the threshold \(32/U^{a_1}\), and let the small product range over all products from the nonanchor slots. Delete crowded raw edges as there; require their conditional probability for each omission to be \(\le U^{-\Delta/3}\). Summing over possible competing integers costs only
\[
                      O_K((J+1)^{2K}U^{-2\Delta/3})
\]
in failure measure, because there are at most \(U^{a_2}\) possible competing nonanchor products. The clean block perturbation has norm \(O_K(U^{-\Delta/6})\), by one-sided summation and Schur. The one-step mass for the comparison to arithmetic has the same good-state conditioning and the same two orientation charges as in R57 §3.

In a fully excited raw transition fix the s arriving primes in \(\mathcal H\) from the exposed registers, at most \((KR)^s\) choices. The determinant is the old list product minus the new product times the common omission part. At every fixed anchor prime the old list product is a unit and is its residue, independent of the omission. The prescribed lines thus give a **single** residue for the complementary coefficient of the new position modulo the product of the s primes. This product is at least \(U^{a_1}\). As in R57 there is at most one uncrowded integer equal to the common omission times the incoming nonanchor product. It recovers both factors and all their labels by disjointness. Consequently the full side of the raw Schur test costs \(O_K((KR)^s(J+1)^{-K})\); an unchanged side costs \(O_K(1)\). Comparisons use the first state test only. This proves the dirty norm saving \(L^{-E_*}\) with room, by (2). The old spacing assumption in Hughes (4.3), (7.2)–(7.3) and (8.5) is no longer used. For the clean estimate take \(A_0=K+E_*+10\); the ordered-list proof costs \(O_K(L^{\vartheta-A_0})\) plus negligible terms, using only disjointness and the upper and lower cutoff bounds, as in [R47 §2](../../round47/lead/sparse-operator.md).

For specificity, the other growth checks in [R48 slope-net §§3–4](../../round48/lead/slope-net.md) and [Hughes §8](https://arxiv.org/html/2612.15815v1#S8) are:
* the log path mass and modulus size have bound \(O_K((1+J+R)(L^\vartheta+\ell))=o(L)\), the probe tests add only \(\exp(O_K((1+J)L^\vartheta))\) possible boundaries per step and no extra residue conditions;
* \(\log(d_0Y_{\rm slot})=O_K(J L^\vartheta)=o(R)\), \(J\log L=o(R)\), \(R\log L=o(L)\), with \(Y_{\rm slot}\) the active scale of (8.1); thus the localization and \(x^{-1/4000}\) costs are harmless;
* all collision and one-step costs above beat every fixed log power. The prime bands need not start at \(\mathfrak f\): the proof of (8.15) requires of the extracted prime dyad P only \(2P>\mathfrak f\), \(\log P\le L^\vartheta\), and harmonic normalization bounded below, as stated before Lemma 34. The long Möbius estimate and the Type I reduction remain unchanged, with \(Z_*=\exp(L^{1-\kappa}),\ U_s=x^{1/5}\) in [R47 thin-transfer §§2–3](../../round47/correlation/thin-transfer.md). Both checks use the displayed **cutoff** \(\mathfrak f\), not separation. The shift in all these steps is the original fixed \(\nu=-h\) of Hughes: all labels exceed \(|h|\); the real-root map uses \(E=\mathrm{diag}(1,-\nu)\) of Lemma 31, and \(-\nu r\bmod1\) preserves Lebesgue measure. Only constants in the supports and the slope net change.

These checks give the same (8.10) and (8.11) after the replacement. To see the accuracy margin, use \(C=2,\ D_*=10(A+10)\) in the long Type II estimate: \(E_*>2D_*+2C+8\). Summing the \(O(L^2)\) dyads and the \(O(L)\) half-integer Perron budget still fits (4); the Type I/model cutoff can be chosen at higher fixed precision independently. The multiplicative twists on the short primes are permitted in the original proof.

## 3. Overlapping consecutive counts

The restriction in §1 is precisely
\[
                   \frac1{1+\rho}<\frac{1-2\alpha}{1-\alpha}.
\]
Choose \(\vartheta,j,r\) as in §2 so the left side is still strictly smaller than \(j/r\) (take \(\vartheta\) close to \(\alpha\), r near \(1-\vartheta\) and j just below \(r-\vartheta\)). Fix \(\gamma\in(1/(1+\rho),j/r)\), \(A=100(\tau+\beta+10)\), and take k sufficiently large with \(s=\lceil\gamma k\rceil\). For \(K=k,k+1\) use s anchor slots in both branches. Then (2) holds for both.

Choose constants \(1<u<v<\rho\) close enough to 1 and \(\rho\) respectively that \(\gamma v>(1-\gamma)u\). At \(K=k\) use s centers near v and \(k-s\) near u. At \(K=k+1\) use s centers near v and \(k+1-s\) near \(u'=u(k-s)/(k+1-s)>1\), increasing k if necessary. Within each group perturb the centers by arbitrarily small distinct offsets of sum zero. The common sum is \(S=sv+(k-s)u\). Give each center a sufficiently small symmetric interval in exponent coordinates so the slots within each branch are disjoint and (3) holds. There is no requirement that the two different branches have disjoint bands. Write \(\mathcal D_K\) for their product sets.

Choose \(\epsilon>0\) sufficiently small that the last slot of each branch contains its center plus or minus \(4\epsilon\), and put
\[
 \mathcal C=\{c:X/U^{S+\epsilon}<c\le X/U^{S-\epsilon},\
    c\text{ has no prime in }(U,Z],\ (c,m)=g,\ (c,h)=1,\ c+h\text{ odd}\},
 \qquad g=(a-h,m),\quad m'=m/g .
\]
Then
\[
                  \sum_{c\in\mathcal C}\frac1c
                      \gg\frac{\log U}{g\,G(m')},\qquad G(n)=n/\varphi(n).     \tag{5}
\]
Indeed \(c=g c_1,\ (c_1,m')=1\), with \((g,h)=1\). The other fixed exclusions enforce coprimality to h and the required parity; if h is odd and m even then g is even, so there is no incompatible parity. On each contained dyad count the \(c_1\) satisfying the fixed conditions by inclusion-exclusion modulo primes of \(m'h\) and 2, and exclude the middle interval by two adjacent Bonferroni orders at \(C\ell+O(1)\). Its reciprocal mass is \(\log\rho+o(1)\), leaving a fixed positive fraction. The moduli and total floor costs are \(X^{o(1)}\) on dyads of length \(X^{1-o(1)}\). The retained fraction is \(\gg 1/G(m')\) with constants allowed to depend on the fixed parameters. There are \(\asymp\log U\) full dyads. This proves (5).

## 4. True common rows

Let \(N_K(c)\) count \(d\in\mathcal D_K\) with \(X<cd+h\le X+H\) prime and \(cd+h\equiv a\bmod m\). Denote by \(T_K(c)\) the same sum with the primality test replaced by \(\Lambda_w(cd+h)\). We first show for **every** \(c\in\mathcal C\)
\[
                  T_K(c)\gg {G(m)H\over\varphi(m')c\log U}.           \tag{6}
\]
Fix the primes of the first \(K-1\) slots in subintervals around their centers of radius \(\epsilon/(2K)\), decreased further if needed to fit inside their slots. Let d' denote their product. By the common total S, the interval \(\mathcal J/(cd')\), \(\mathcal J=(X-h,X+H-h]\), is contained in the last slot: the log-base-U displacement from its center is at most \(2\epsilon\) for X large. Its length is \(H/(cd')\), with relative length \(\gg L^{-\beta}\). The required last prime lies in one reduced class modulo \(m'\), since \((cd',m)=g\). At each prime dividing m the output is automatically a unit, giving the full model normalizer \(G(m)\). At other primes \(l\le w\) either no residue on the units is forbidden or just one is forbidden by \(cd'p+h\ne0\bmod l\); at 2 there is never an obstruction by the condition on c. Thus the remaining normalized survival factor is bounded below by the positive product \(\prod_{l>2}(1-(l-1)^{-2})\).

This local estimate holds with the stated cut: use two adjacent Bonferroni orders \(C\ell+O(1)\) for the forbidden units, the factorial tail using \(\sum_{l\le w}1/l=O(1+\log\ell)\), and maximal prime Bombieri–Vinogradov at the last slot scale \(Y'\asymp X/(cd')\). The moduli are distinct \(m'd''\), with squarefree \(d''\) coprime to m, at most \(\exp(O(\ell^2))=(Y')^{o(1)}\). Since \(\log Y'\asymp L^\alpha\), any required fixed L-power saving is available, even after \(\varphi(m')\), the relative interval length and the \(O(\ell)\) normalizer. Hence the last-slot sum is \(\gg G(m)H/(\varphi(m')cd'\log U)\). Summing \(1/d'\) over the selected subintervals gives a fixed positive lower bound by Mertens. This proves (6).

For both branches (4) gives
\[
        \sum_{c\in\mathcal C}|L N_K(c)-T_K(c)|=o(H/\varphi(m)).         \tag{7}
\]
In detail insert the unit condition on d by characters modulo \(m'\), choosing the right-hand residue separately at each c, and take the absolute phase on c. The expanded cost is at most m. Impose the interval by half-integer Perron on the product cd, using \(O(L)\) absolute integral cost and multiplicative d weights; choose the height \(X^4\) and retain \(X<cd+h\le 2X\) from (4). The pairs \((c,d)\) have multiplicity at most one at a given cd since the middle factors are exactly d and its slots are disjoint. Thus proper powers cost \(O(\sqrt X L^2)\), and removing the variation of the prime log costs at most \(O(H/(\varphi(m)L))\) by the prime number theorem in the original progression. This gives (7).

Every record in a given c row has the same B,T; the two branches have signs \(\lambda(c)(-1)^k\) and its negative. Hence every deterministic predictor makes at least
\[
 \sum_{c\in\mathcal C}\min(N_k(c),N_{k+1}(c))
       \gg \frac{G(m)H}{L\varphi(m')\,gG(m')}
       = \frac{H}{L\varphi(m)}
\]
errors, by (5)–(7). This is a positive fraction of the true sample. The estimate does not equate prime values from the two branches or imply any prescribed additive difference between them.
