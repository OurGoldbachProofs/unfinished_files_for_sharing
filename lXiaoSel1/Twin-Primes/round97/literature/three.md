# R97-L4 · Erase the semiprime layer by one fixed residue contrast

**Scope.** This is a paper reduction, not an upper bound for its new test. Its first identity uses no special prime-distribution input beyond [LD12](../../round89/long-divisors/riesz.md) and ordinary Bombieri–Vinogradov (BV). The second uses the existing W cap of [R97a](../lead/signed.md), not either Li branch. It is an alternative to [R97e](../lead/pure.md), **not** an improvement for the same statistic.

## 1. Definitions and statements

Fix either \(h=+2\) or \(h=-2\) throughout. Write \(L=\log X,\ \mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-1/(\ell-1)^2),\ H=\mathfrak S_2 X/L^2\),
\[
 [g]=\frac{1}{H}\sum_{X<n\le 2X}1_{\mathbb P}(n+h)g(n),\qquad
 B_X=[1_{\mathbb P}],\quad F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2.
\]
There is **no presieve, no squarefree restriction, no lower cutoff on the least prime**, and no summation over h. Define \(x=\log_X P^-(n),\ v_p=\log_Xp,\ \lambda(n)=(-1)^{\Omega(n)},\ a=.182,\ b=.206\). Use
\[
 u_0(n)=b_0(v)=1,\qquad b_1(v)=1-3\,1_{a<v\le b},
 \qquad
 u_1(n)=\begin{cases}
  1 & x\le a,\\
  -2 & a<x\le b,\\
  (3\lambda(n)-1)/2 & x>b .
 \end{cases}
\]
Set \(D_2(z)=4z(1-z)\), \(R(n)=1-2\,1_{3\mid n}\), and
\[
 \begin{split}
 D&=\sqrt X\exp(-L^{1/4}),\\
 J_i(n)&=\sum_{\substack{p\mid n,\ p\ {\rm prime}\\3<p\le D}}
      b_i(v_p)D_2(\log_n p),\qquad M_i(n)=R(n)J_i(n),\\
 T_i&=[1_{\Omega(n)\ge3}\{u_i(n)F(n)-M_i(n)\}]\qquad(i=0,1).
 \end{split}
\]
A prime divisor appears only once, even if repeated. All statements also hold with \(D=\sqrt X/L^A\) for any fixed \(A\ge12\). The claims are
\[
 \boxed{ B_X+T_0=4+o(1),\qquad
         \liminf_X(B_X+T_1)\ge .87696365627962 .}             \tag{1}
\]
In particular a strict upper gap \(\liminf T_0<4\) is **equivalent** to \(\limsup B_X>0\), a positive normalized subsequence (stronger than mere infinitude). The analogous strict gap at the second number is sufficient, not asserted necessary.

## 2. The two classes cancel, before taking absolute values across p

Write \(\chi_3(1)=1,\chi_3(2)=-1,\chi_3(0)=0\) modulo 3. On our actual sample with \(n+h>3\),
\[
       R(n)=\operatorname{sgn}(h)\,\chi_3(n+h).
\]
For \(h=2\), the allowed n classes 0,2 give \(n+h\) classes 2,1 respectively; for \(h=-2\), the allowed n classes 0,1 give \(n+h\) classes 1,2. In either case exactly the first class has \(R=-1\). The equality is not used at \(n+h=3\); this single integer is absent when \(X>5\). We work only with \(p>3\), so \(h\) is a unit modulo p and the two progressions
\[
   n+h\equiv h\bmod p,\qquad n+h\equiv 1\ {\rm or}\ 2\bmod 3
\]
are distinct reduced classes modulo \(3p\), each with the **same** density \(1/\phi(3p)=1/(2(p-1))\). Thus their model terms cancel exactly, with the same moving weight \(D_2(\log_n p)\). Equivalently the p model minus twice the 3p model is zero.

More precisely,
\[
  \sum_{3<p\le D,\ p\ {\rm prime}}
   \left|[1_{p\mid n}R(n)D_2(\log_n p)]\right|=o(1).          \tag{2}
\]
Use [Vaughan's BV statement, pp.1,3](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3) at \(3X\), \(Q=3D\). The total maximal \(\psi\)-error over all these moduli is
\(O(XL^{-10}+\sqrt X\,Q\log^6(3XQ))=O(XL^{-6})\).
Prime powers add \(O(Q\sqrt X)\). On \(X+h<t\le2X+h\), partial summation against \(D_2(\log p/\log(t-h))/\log t\) costs \(O(1/L)\) in supremum plus variation, uniformly in p. Thus the errors remain \(o(H)\) before division. There is no assertion that either progression has small mass by itself. In particular \([M_i]=o(1)\); no replacement of the individual \(\log_n\) by \(\log_X\) is made in this cancellation.

## 3. Exact layer accounting

There is no term of \(J_i\) on a prime n; the remaining coefficients on primes are \(1,-2\), respectively. For a semiprime \(n=pq,\ p\le q\), with \(3<p\le D\), one has \(q\ge\sqrt n>D,\ R=1,\ u_i(n)=b_i(v_p)\), and \(F(n)=D_2(\log_n p)\). Thus the semiprime cancels pointwise. The prime 2 cannot divide n. The exceptional cases are the same in both tests:
* \(p=3\) has no marked term, since \(q>D\). Its F is \(O(1/L)\). The two linear forms q and \(3q+h\) have two distinct roots at every prime \(>3\), one forbidden residue at 2 and at 3. The ordinary upper sieve gives \(O(X/L^2)\) hits, hence normalized weighted price \(O(1/L)\).
* \(p>D\) has no marked term, \(u_i=1,\ 0\le F\le1\). Squares \(p=q\) have \(F=1\) and cost \(O(\sqrt X/H)\). For \(D<p\le\sqrt{2X}\), sieve q and \(pq+h\) over \(q\asymp X/p\), through \((X/p)^{1/1024}\); p is larger than all sieving primes. Exactly as in [B33 §1](../../community/batch33/center.md) the uniform upper bound is \(O(X/(pL^2))\). Mertens gives \(\sum_{D<p\le\sqrt{2X}}1/p=O(L^{-3/4})\) or \(O_A(\log L/L)\) for the logarithmic cut, hence \(o(1)\) in the common units.

Consequently
\[
    [u_iF]=(1-3i)B_X+T_i+[M_i]+o(1).                              \tag{3}
\]
The true uncut price \([F]\to4\) is [LD12 §1](../../round89/long-divisors/riesz.md) at \(a_{\rm LD12}=1/2\). For the second form, using [R97a §2](../lead/signed.md)'s algebra only above \(x>.182\),
\[
 [u_1F]=[F]-3\{B_X+V_2((a,b])+V_3(>a)+V_5(>a)\}+o(1).
\]
Here \(V_j\) is F restricted to squarefree n of order j and the indicated x range. Repeats in that fixed rough region are negligible, six factors there are impossible, the even fourth layer is zero, and \(V_5(>a)\le0\). The low region is left **intact**, not bounded by a high-layer sign. Thus
\[
 B_X+T_1=4-3\{V_2((a,b])+V_3(>a)+V_5(>a)\}+o(1).
\]
The W cap \(V_2((a,b])+V_3(>a)\le1.04101211457346+o(1)\) from R97a §1 proves (1). There is exactly **one** B on the left. No new prime lower bound follows.

## 4. The large opposite signs that replacing the presieve exposes

The cancellation in (2) does **not** mean the new signed problem has small total variation. In T there is a term \(+J_i\) for \(3\mid n\) and \(-J_i\) for \(3\nmid n\). For \(i=0\) these are respectively nonnegative and nonpositive. For \(i=1\) the individual p terms reverse signs precisely in the middle band \((a,b]\). Uncut F on the low layers is also kept with sign, including n with repeated factors. To calibrate the issue, for \(j=0,1\)
\[
 [1_{\Omega\ge3}1_{1_{3\mid n}=j}J_i]
  =\frac{L}{2\mathfrak S_2}\int_0^{1/2}4b_i(v)(1-v)\,dv+o(L).      \tag{4}
\]
For the all-integer sums use the two main terms in §2 separately; replacing \(\log_n\) with \(\log_X\) here costs relative \(O(1/L)\) in each positive D term. The reciprocal-prime sum tends to the displayed integral by Mertens, with the lower tail bounded by \(\sum_{p\le X^\delta}(\log p)/(pL)\ll\delta\). Removing the semiprimes costs \(O(1)\) by the same two-form sieve over all \(p\le D\), omitting the prime p if it lies below the sieve cutoff (its factor is uniformly bounded). Alternatively split the weight into its positive and negative p-bands first. The integral for \(i=0\) is \(3/2\), and for \(i=1\) subtract \(12\int_a^b(1-v)\,dv\). Thus even on the composite-only summation the two sectors are individually of order L. Taking their absolute prices first loses the constant scale. This is a genuine change from the fixed-support test; its hypothesis cannot be imported.

[three97.py](three97.py) checks (3) before dropping either exceptional semiprime set using exact additive bit lengths, \(X=2^{16},D_{\rm toy}=190\). For \(h=+2,-2\) respectively it sees 1045/1073 canceled semiprimes, 514/441 at 3, 112/114 at the upper edge (0/5 squares), 2349/2403 order-at-least-three entries divisible by 3 and 1022/1011 others. This tests algebra, not an asymptotic bound.
