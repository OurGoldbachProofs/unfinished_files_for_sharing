# R35 · Exact one-threshold obstruction at the square root

**A dual certificate only for the stated price ledger.** It rules out obtaining a *positive allowance* by merely changing the signed prices on all one- and two-label divisors below \(\sqrt X\) at a single fixed input cutoff, with the current separate row estimates. It does not rule out a true correlation estimate, an input with two rough cutoffs, or any different analytic comparison. All measures below are ordinary single-list measures. No distribution model for shifted primes is posited.

## 1. Class of procedures tested

Use the notation of [R34 two-label](../../round34/repository/two-label.md), now with \(1/7\le a\le1/4\). Keep actual \(Y_a=1_{P^->X^a}\), \(C_a=Y_a-P\). On a list of exponents \(x_i>a\), of sum one, write \(\mathcal C=1_{\#\text{parts}\ge2}\). Consider all scores
\[
 B=\sum_{x_i\le1/2} s(x_i)+\sum_{i<j,\ x_i+x_j\le1/2} q(x_i,x_j) .  \tag{1}
\]
The two functions are arbitrary bounded measurable real functions, q symmetric; either sign is allowed. No constant term or other whole-list dependence beyond the one common rough cutoff is included. Write m for the ordinary measure, with mass \(m_k(a)\) on k parts, and \(c_a=m(\mathcal C)\). For \(u,v>0\), set
\[
 \mathcal E_{u,v}(B)=
       u\,m((B-\mathcal C)_+)+v\,m((\mathcal C-B)_+).
\]
For example, on the original integers price \(D(B)=[Y_aB,C_b]-c_b m(B)\) in the comparison of [R35 caps §2](../lead/caps.md). Upper and lower per-unit prices \(U_b,V_b\) for the opposite \(Y_b\), an upper \(D_P\) for the opposite P, and a lower \(L_a\) for \([Y_a,P]\), give the allowance
\[
       L_a-c_a u-\mathcal E_{u,v}(B),
 \qquad u=U_b-c_b,\quad v=c_b-V_b+D_P.                          \tag{2}
\]
This presumes the quoted bounds on the corresponding nonnegative weights. Indeed apply the exact identity of [R34 short §1](../../round34/lead/short.md) and use \([(\mathcal C-B)_+,C_b]\ge (V_b-D_P)m((\mathcal C-B)_+)\), \([(B-\mathcal C)_+,C_b]\le U_bm((B-\mathcal C)_+)\), on the indicated rough supports. If using positivity instead, clip v to \(c_b\). There is no need for analytic transfer for arbitrary measurable functions: enlarging the optimisation domain to them can only help in maximizing (2). At \(b\le.2\) one has \(c_b\ge c_{.2}>1.80\). Our obstruction applies even at \(u=1,\ v=1.7\), and more strongly at \(u=1,\ v=2\). These deliberately favorable prices improve on the separate U,V with \(D_P=3.269\).

## 2. A signed annihilator of all the allowed tests

Let \(f_j(t)\) denote the ordinary density at sum t of lists of j parts above a. The j labels have density \(\prod dx_i/x_i\) divided by \(j!\), eliminating one differential at the sum. Let \(T_j(t)=tf_j(t)\). It is nondecreasing in t by the recurrence of [R34 rough-prices §5](../../round34/correlation/rough-prices.md). Write G for the three-part cell with no giant above \(1/2\), g for its mass. On a five-part list let H count unordered pairs with sum above \(1/2\), and write \(h_5=m(1_{\#=5} H)\). There is no giant on a five-part list in our range.

For **any** \(1.7\le A\le2.269\), define an ordinary signed density \(\psi\) as follows:

* It is 1 on G and \(-A\) on all five-part lists.
* On a three-part list with a giant and other labels x,y it is \(A T_3(1-x-y)\).
* On a two-part list \(x,1-x\) with \(x<1/2\), put \(t=1-x,\ l=\max(a,1/2-x)\) and use
\[
 \psi_2(x)=-\log\frac{t-l}{l}
       -A t\int_{\sum U=t,\ |U|=4}
          (\#\{y\in U:x+y<1/2\}-1)\,d\mu_{a,t}(U).                \tag{3}
\]
Here \(\mu_{a,t}\) is the ordinary measure just described at total t. Set \(\psi=0\) on all other lengths.

Then \(m(\psi B)=0\) for every B in (1). Indeed, at a low pair x,y the last coordinate of a three-part list is the unique giant \(r=1-x-y\). Its contribution times its density is \(A T_3(r)/r=A f_3(r)\), exactly cancelling the five-part continuation with three free labels. Both have the same selected-pair factorial. At fixed singleton x the two-part density, after removing \(dx/x\), is \(1/t\); the G density is
\[
 \frac12\int_l^{t-l}\frac{dy}{y(t-y)}=\frac1t\log\frac{t-l}{l}.
\]
The giant-three term with x fixed is \(A\int_{a<y<.5-x} f_3(t-y)\,dy/y\). Marking y in the unordered four-part remainder gives exactly the count inside (3) without the minus one. The five-part term is \(-A f_4(t)\). Formula (3) therefore cancels every remaining singleton contribution.

All these densities are between \(-A\) and 1. In the giant-three case \((1-x-y)/a\le5\), so \(T_3(1-x-y)\le m_3(1/5)<.407\). In (3) the log is at most \(\log(1/(2a))\le\log(7/2)<1.254\), by checking the increasing and decreasing pieces at \(x=.5-a\). The integral including t lies between \(-T_4(t)\) and \(3T_4(t)\), with \(T_4(t)\le m_4(1/6)<.079\) by scaling \(t/a\le6\). Thus \(1.254+3A\cdot.079<A\), and \(A\cdot.079<1\). No extension of these bounds to an unrestricted model is needed.

## 3. What this proves and when it is sharp

The pointwise inequality \((d)_+ + A(-d)_+\ge\psi d\), applied to \(d=B-\mathcal C\), shows
\[
        \mathcal E_{1,A}(B)\ \ge\ 2g+A(6m_5(a)-h_5).               \tag{4}
\]
To evaluate the dual take \(B_0=N-\#\{i<j:x_i+x_j<1/2\}\), where N counts labels at most \(1/2\). On a two-part or giant-three list it is 1, on G it is 3, on five parts \(B_0-\mathcal C=H-6\). No other length is seen by \(\psi\). The right side is exactly \(m(\psi(B_0-\mathcal C))=m(\psi(B-\mathcal C))\).

If \(a\ge1/6\) then \(h_5=0\), four parts cannot have a giant and give \(B_0=1\) by complementary pairs, and six or more parts have zero ordinary mass. Thus **equality** holds at \(B_0\) and this is the exact minimum, even with arbitrary signed, nonconstant prices. By homogeneity the same is true for \(\mathcal E_{u,v}\) when \(v/u\) is in the stated interval. At \(a=1/6,\ A=2.269\) it is about .85323138, using [R34's \(m_5\)](../../round34/repository/two-label.md). Below \(1/6\) we use only the inequality, and leave the four- and six-part residuals uncharged.

For the high pair mass split off the remaining three labels of total \(t<1/2\). Their integral is multiplied by \(f_2(1-t)=\log((1-t-a)/a)/(1-t)\). This log is at most \(\log3<1.1\) since \(t\ge3a\) and \(a\ge1/7\). The factor \(1/(1-t)\le2\), the three remaining reciprocal coordinates are at most \(1/a\) each, and the translated simplex volume is \((.5-3a)_+^3/6\). The three-label factorial gives
\[
                  h_5\le1.1\,\frac{(.5-3a)_+^3}{18a^3}.         \tag{5}
\]

The sharp conclusion for \(a\ge1/6\) even permits an arbitrary additive constant on \(Y_a\) in (1): put \(\psi_1=2g+6A m_5(a)\) on the mass-one prime atom. Then \(m(\psi)=0\) by (4)'s dual evaluation, and \(\psi_1\le1\) because both g and \(m_5\) decrease in a and the bounds at \(1/6\) give \(2g<.84134\), \(m_5<.000875\). All previous cancellations are unchanged.

## 4. Price test over the full interval

For the screen use the optimistic comparison
\[
 L_a^\dagger=\tfrac72\log3-4\log(6a/(1-a))+
 \begin{cases}.08871853282407,&a<.18,\\
 .10847357958622,&a\ge.18.
 \end{cases}
\]
At and above \(1/6\) this is the [R34 §1](../../round34/correlation/rough-prices.md) price. Below \(1/6\) **grant** all the same first-cut positive gains through \(1/6\), even those no longer available. This overstates the allowance from any subset of those retained cells, not a proved sieve lower bound below \(1/6\). There is no optimality assertion for alternative analytic transfers. Likewise on the opposite side \(u\ge1,\ v\ge1.7\) are the assumptions of the screen. For example the usual linear sieve has upper price at least \(1+c_b\) and lower price at most \(1+c_b\): the upper function decreases and the lower increases, sandwiching their average at sieve ratio \(1/b\), which after normalization is \(1+c_b\). This explains these optimistic assumptions for the separate row prices at \(b\le.2\).

The upper comparison for (2) with \(u\ge1,\ v\ge A\) is
\[
       L_a^\dagger-c_a-2g-A(6m_5(a)-h_5).                         \tag{6}
\]
Run **py -3 -B single_screen.py**, using only integer and rational decisions. For \(A=2\) (6) is below \(-.00970\) on \([1/7,1/6)\), below \(-.01489\) on \([1/6,.18)\), and below \(-.02997\) on \([.18,.25]\). Even at \(A=1.7\) it is below \(-.0060\) throughout. No cancellation estimate on a shifted sum is implied.

Here is the certificate detail. Bound \(c_a\) below by \(m_2+m_3+m_4+m_5\), where \(m_2=\log((1-a)/a)\), and evaluate \(g=m_3-g_3\) by subtracting the mass of giant triples,
\[
 g_3=\int_{2a}^{1/2}\frac{\log((t-a)/a)}{t(1-t)}\,dt .
\]
As in R34 §5, define \(J(z,c)=\int_0^z \log((1+v)/(1-v))\,dv/(c-v)\).
Then \(m_3=J((1-3a)/(1-a),1)\), \(g_3=J(1-4a,1-2a)\). In the integrand the coefficients satisfy \(h_0=0,\ h_j=(h_{j-1}+2\,1_{j\ {\rm odd}}/j)/c\le2j/c^j\). Recursively enclose \(z^jh_j\) at scale \(10^{16}\), rounding down or up; the integrated tail after degree 100 is below \(2z(z/c)^{101}/(1-z/c)\), with \(z/c\le2/3\). Standalone logarithms use the positive atanh series through degree 99 with the geometric remainder.

For \(k=4,5\), let \(d=(1-ka)_+\). The translated simplex has volume \(d^{k-1}/((k-1)!k!)\), including the unordered factor. The mean of the coordinate product p, by monomial integration, is
\[
        M=\sum_{j=0}^{k}\binom{k}{j}a^{k-j}d^j
                    \frac{(k-1)!}{(k+j-1)!}.
\]
Divide that volume by M for a Jensen lower bound on \(m_k\). At \(k=4,\ a=1/6\), p lies between its vertex value \(p_0=1/432\) and its equal-coordinate maximum \(p_1=1/256\). Taking the expectation of the chord \(1/p\le(p_0+p_1-p)/(p_0p_1)\) gives the upper bound \(m_4<.079\) used in §2.

On each grid cell \([i/N,(i+1)/N]\), \(N=42000,\ 6000\le i<10500\), use the left endpoint for \(L^\dagger\) and (5), and the right endpoint for all lower masses, including g by nesting of its region. The price jump at .18 starts its own cell; a cell ending there is right-open. These outward directions also overpay when the bound (5) exceeds the actual high-pair correction. No sampled maximization is relied on.
