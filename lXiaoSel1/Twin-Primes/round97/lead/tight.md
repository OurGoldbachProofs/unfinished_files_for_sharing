# R97i · Grouped high-order transfer: a tight vector and cancellation of the small trigger primes

**Statement of scope.** The transfer in §§1–3 uses [R97g](recursive.md)'s original coefficients and only its ordinary BV and elementary two-root upper estimates. The numerical lower bounds in §4 additionally use [R97-L1 (1)](../literature/forced.md) and [R97h's directed integral receipts](signed-pairs.md). These are paper results with those inputs, not a twin-prime lower bound and not a priority claim.

## 1. Two norms; one old statistic

Fix \(h=2\) or \(h=-2\) separately, \(H=\mathfrak S_2 X/L^2,\ L=\log X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) over primes. Write
\[
     [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h) f(n).
\]
Use the unchanged \(a_d^*(y),c_{d,j},C_d,W_d,Z_d,\ell_d,M_k\) of R97g (4)–(9), integer \(k\ge3\) fixed, \(D=X^{1/2-\delta},\ 1000\log L/L\le\delta\le1/8,\ \delta\to0,\ h_d=1/2-\log_Xd\). In this paper all d and t indices are odd, squarefree and \(\le D\). The only d needed are **parents**, \(1\le\Omega(d)<k\). Define
\[
 \begin{split}
 K_d(m)&=C_d(m)-
 \sum_{\substack{j\mid m,\ \Omega(j)=k-\Omega(d)\\
                    \mu^2(dj)=1,\ dj\le D}}
      C_d(j)C_{dj}(m/j),\\
 R_d^{\rm hi}&=-[1_{d\mid n,\ \Omega(n)\ge k+2}\,a_d^*(n)K_d(n/d)].
 \end{split}                                                        \tag{1}
\]
These are exact summands: for every n on our axis,
\[
 M_k(n)=\sum_{d\mid n,\ d\ {\rm parent}}a_d^*(n)K_d(n/d).
\]
Indeed expand only the order-k coefficient in R97g (6); the order-k difference of a quadratic vanishes. Repeated-prime d already have zero coefficient. Thus the full signed high test of R97g is
\[
   [1_{\Omega(n)\ge k+2}(F-M_k)]
   =[1_{\Omega(n)\ge k+2}F]+\sum_d R_d^{\rm hi} .
\]
No extra centered summand or freedom in choosing the arrows was introduced.

Our first conclusion is
\[
               \sum_d|R_d^{\rm hi}|\ll_k 1.                         \tag{2}
\]
This is continuous control as \(\delta\to0\) of the signed high rows tested against **any bounded coefficient of d**, including data-dependent choices. The absolute value is **outside** the n summation for each d. We are not asserting a uniform price for independent choices by \((n,d)\) or by the child j.

There is a much more precise description. Write \(\ell_1',\ldots,\ell_{k+1}'=3,5,\ldots,P_k\) for the first \(k+1\) odd primes in order, \(U=\prod_{i=1}^{k+1}\ell_i'\). Define the core of d by \(t=d/(d,U)\), and
\[
 \mathcal H_t=\sum_{d:\ {\rm core}(d)=t}R_d^{\rm hi},\qquad
 \mathcal V(n)=1_{\{\Omega(n)\le k\ {\rm or}\
                   (\Omega(n)=k+1,\ P^+(n)<n/D)\}} .
\]
Take any \(P_k\le Y=X^{o(1)}\), including \(Y=P_k\). Put, for \(t>1\),
\[
 R_t=[1_{t\mid n}\,1_{P^-(n)>Y}\,\mu^2(n)\,\mathcal V(n)\,W_t(n/t)]\ge0 .
\]
Then
\[
 \boxed{\quad |\mathcal H_1|+
           \sum_{t>1}|\mathcal H_t-a_t^*(X)R_t|=o(1).\quad}             \tag{3}
\]
Here \(a_t^*(X)\) is evaluated by the same continuous formula at the left endpoint. This controls **the entire vector**, not just one signed sum. In particular the sign dictated by the deterministic coefficient holds up to summable exceptions in weighted mass. The true measures \(R_t\) on the other axis are not asserted to be their ordinary predictions.

## 2. Uniqueness at the opposite edge and tightness

Write
\[
 V^*(n)=1_{\{\Omega(n)\le k\ {\rm or}\
        (\Omega(n)=k+1\ \land\ (\mu^2(n)=0\ {\rm or}\ P^+(n)<n/D))\}},
\]
where the final clause is parsed as \(\Omega(n)=k+1\) **and** either \(\mu^2(n)=0\) or \(P^+(n)<n/D\). Then
\[
 \sum_d\left|R_d^{\rm hi}-
        [1_{d\mid n}V^*(n)a_d^*(n)C_d(n/d)]\right|=o(1).               \tag{4}
\]
Indeed the all-order mean in each parent row of (1) cancels by the residue test of R97g §3. All errors are summable before grouping: for every outer \(e=d\) or \(dj\) the preimages in the lcm expansion cost \(O_k(\tau(l)^3)\) at modulus l, since for fixed e at most \(2^k\) parent choices occur. The constant \(C_d(j)\) is \(O_k(1)\), and the dyadic variation of \(a_d^*(n)\) is bounded. The moduli are still \(\le\sqrt X L^{-400}\) and odd. Thus R97g's actual BV argument applies.

On \(\Omega(n)\le k\) no child can occur: dj has k factors and is proper. On \(\Omega(n)=k+1\), any child forces \(n/(dj)\) to be a **single prime** \(r\ge n/D>\sqrt n\). It is necessarily unique. This child exists precisely when \(P^+(n)\ge n/D\) and n is squarefree: r cannot repeat, so any repetition would occur already in dj; conversely on a squarefree row r does not divide d and \(j=n/(dr)\) works. Now \(C_d(n/d)=C_d(j)\) and \(C_{dj}(r)=1\), since r exceeds all radii and triggers. Thus the child cancels the parent exactly on these rows; this proves (4), with a selector independent of d.

Here is the quantitative estimate used to sum (4) and justify all later truncations. For fixed \(0<\epsilon<1/(20k)\), call a low incidence \((n,d)\) bad if \(h_d\le\epsilon\) or if n has **any** prime \(p>P_k\) with \(\log_Xp\le\epsilon\). We have
\[
 \begin{split}
 \sum_d[1_{\Omega(n)\le k+1,\ d\mid n}|a_d^*(n)C_d(n/d)|]&\ll_k 1,\\
 \limsup_X\sum_d[1_{\{\Omega(n)\le k+1,\ d\mid n,\ {\rm bad}\}}
             |a_d^*(n)C_d(n/d)|]&\ll_k
                     \epsilon(1+\log(1/\epsilon))^{k-1}.             \tag{5}
 \end{split}
\]
Both hold with \(a_d^*(X)\) instead of \(a_d^*(n)\). In particular (2) follows, and the second line of (5) also prices the actual terms \(a_t^*(X)R_t\) on these cuts since \(C_t=W_t\) on \(P^-(n)>P_k\).

To prove this, \(m=n/d\) has at most k prime factors and \(m>\sqrt X\). Choose its largest prime r, so \(r>X^{1/(2k)}\). Write \(n=drm'\). With d and \(m'\) fixed, sieve the two actual primes \(r,dm'r+h\) as in R97g §4, giving the normalized upper count \(O_k(1/(dm'))\). It is legitimate to drop the ordering, restrictions or repetitions of r in this upper bound. Bound the weight first by \(O_k(1)\) and also, for **every** prime \(p>P_k\) dividing \(dm'\), by \(O_k(\min(1,v_p/h_d))\), \(v_p=\log_Xp\), using R97g (8)–(9). This still holds if a prime appears on both sides, using the bound on the d coefficient.

On \(u\le h_d\le 2u,\ h_d\le1/4\) one prime of d has exponent at least \(1/(4k)\). Once the remaining factors are fixed, its reciprocal sum costs \(O_k(u+1/L)=O_k(u)\) for \(u\ge\delta/2\). For each of the other at most \(k-1\) primes of \(dm'\), use the weight \(\min(1,v_p/u)^{1/k}\) if \(p>P_k\), and 1 otherwise. The product bounds the simultaneous minimum above, even for repeated entries. Each reciprocal sum costs \(O_k(1+\log(1/u))\) by splitting at u and summing logarithmic dyads. The slice thus costs \(O_k(u(1+\log(1/u))^{k-1})\). Summing dyadically gives a bounded total and the stated contribution from \(h_d\le\epsilon\). On \(h_d>1/4\) use the same weights with \(u=1/4\) on at most k primes, at bounded cost without any slice.

For the other bad case, on \(h_d>\epsilon\) choose p of **least** exponent among the primes \(>P_k\) of n, with \(v_p\le\epsilon\). It is neither r nor the large factor of d just chosen if \(h_d\le1/4\). Charge only \(v_p/u\) on a slice, using \(u=1/4\) on the large-slack part. Each unrestricted remaining prime of \(dm'\) is either among the first \(k+1\) odd primes or at least p; its reciprocal sum costs \(O_k(1+\log(1/v_p))\). For any fixed \(b\ge0\),
\[
 \sum_{P_k<p\le X^\epsilon}\frac{v_p}{p}(1+\log(1/v_p))^b
 \ll_b \epsilon(1+\log(1/\epsilon))^b
\]
by dyadic division and \(\sum_{p\le w}\log p/p\ll\log w\). In the slices there are at most \(k-2\) unrestricted remaining factors and their price is summed over \(O(1+\log(1/\epsilon))\) slices, as the factor u cancels \(1/u\). In the large-slack part there are at most \(k-1\) such factors. This proves (5). On compact cuts one may discard any square of a prime \(>X^\epsilon\) at \(o(1)\) total cost by integer counting; **small** prime powers have not been discarded.

## 3. Why the small primes really disappear

Write \(U_i=\prod_{a=1}^i\ell_a'\) and \(b_i=\prod_{a=1}^i(\ell_a'-2)\), \(U_0=b_0=1\). Fix a slack \(\epsilon>0\). For a squarefree \(e=tA\), \(A\mid U,\ (t,U)=1,\ \Omega(e)\le k-1,\ h_e\ge\epsilon\), define \(a_1^*=0\) for this discussion. Uniformly on the dyad,
\[
 a_{tA}^*(n)=
 \begin{cases} b_i a_t^*(n)+O_{k,\epsilon}(1/L),&A=U_i,\\
                O_{k,\epsilon}(1/L),&A\ne U_i\text{ for all i}.
 \end{cases}                                                        \tag{6}
\]
For \(t=1\) this asserts that every coefficient using only these small primes is negligible.

Two facts from the definitions will be useful. When \(j\) has bounded order \(\le k+1\) and contains no prime \(\le P_k\),
\[
 W_{tA}(j)=W_t(j)+O_{k,\epsilon}(1/L) \quad (t>1),
\]
since the coprimality exclusions of the inner divisors of j agree and their coefficients have the approximation in R97g (7), with \(h_{tA}-h_t=O_k(1/L)\). For \(j'=j\,u\), with u supported on primes in U, the same comparison applies to \(W_{tA}(j')\) if the support of u lies in \(A\ell_{tA}\), since these primes are excluded. Otherwise \(C_{tA}(j')=O_{k,\epsilon}(1/L)\): pair inner terms with and without a missing prime of u outside \(A\ell_{tA}\) by the proof of R97g (8). Powers cause no difficulty, since the inner coefficients are squarefree. For \(t=1\) only boundedness of C is needed.

For (6), induct in increasing e using R97g (6). When A is nonempty as a set of primes the quadratic difference term \(\sum_{f\mid e}\mu(f)f_n(f)\) is \(O_k(1/L)\) by pairing at one small prime. For \(t=1\) all lower terms are already negligible. Otherwise only proper divisors \(sU_j\) with \(1<s\mid t\) can contribute at main scale. For a non-negligible \(C_{sU_j}(e/(sU_j))\), either \(A=U_j\), or \(A=U_{j+1}\) with the trigger supplying a multiplier \(-(\ell_{j+1}'-2)\). This proves the non-prefix case. For \(A=U_i,\ i\ge1\), the two contributions to the proper-divisor sum, up to \(O_{k,\epsilon}(1/L)\), are
\[
 b_i\sum_{1<s<t,\ s\mid t}a_s^*(n) W_s(t/s)
       -b_i\sum_{1<s\mid t}a_s^*(n)W_s(t/s)
        =-b_i a_t^*(n),
\]
where the second sum **includes** s=t. Subtracting this in the recurrence proves (6).

Apply (4) on a low row with \(V^*=1\), fixing \(t\mid n,\ t>1\), of slack \(h_t>2\epsilon\). Write \(n=N n_0\) with \(n_0\) supported on U and \((N,U)=1\). Every \(tA\) with \(A\mid\mathrm{rad}(n_0)\) fits below D for large X. It is also a parent: if it had order k, the remaining cofactor would be a prime \(\ge n/D\) and n would be squarefree, contrary to \(V^*=1\); order \(k+1\) would require \(tA=n\). Thus the prefix sum has no missing rung.

If \(\mathrm{rad}(n_0)\) is not a prefix \(U_i\), all terms are negligible. For a nonempty prefix \(U_i\), exactly the two potential main terms at \(U_i,U_{i-1}\) remain. The former contributes \(b_i a_t^* W_t(N/t)\), the latter its negative, since the trigger supplies \(-(\ell_i'-2)\). This cancellation holds unchanged for **arbitrary fixed-prime powers present on the row**, including \(3^2\mid n\). For \(n_0=1\) the survivor is \(a_t^*(n)W_t(n/t)\).

The error \(O_{k,\epsilon}(1/L)\) has negligible total mass: counting all low incidences unweighted costs \(O_k((1+\log L)^k)\) by the same free-r estimate used in §2. The endpoint replacement \(a_t^*(n)=a_t^*(X)+O_k(1/L)\) follows from (5) of R97g. The omitted small-slack cores \(h_t\le2\epsilon\) have \(h_d\le2\epsilon\) for every parent and are covered by (5) with the cut slightly enlarged. The low incidences with a prime in \((P_k,Y]\), and all remaining repeated primes, may now be discarded by (5) and the square count. Send X to infinity at fixed k and \(\epsilon\), then \(\epsilon\downarrow0\). This proves (3).

## 4. Genuine sign consequences

By (3), for any family of real \(|w_t|\le1\), allowed to be chosen after looking at the data,
\[
  \sum_{t>1}w_t\mathcal H_t=
       \sum_{t>1}w_t a_t^*(X) R_t+o(1)
\]
uniformly. In particular the sum of \(|\mathcal H_t|\) on cores of mismatched sign (including zero coefficient) is \(o(1)\). This is **after grouping** by t and summing over n. It does not license an adaptive choice within any one t.

For single-prime cores \(a_t^*(X)=4v_t(1-v_t)>0\). For two-prime cores \(t=pq,\ p<q,\ \beta=x+y\) in the notation of R97h, it is \(-b(x,y)+O_{k,\epsilon}(1/L)\) uniformly on each fixed cut \(h_t>\epsilon\) by R97g (7). Off those cuts use (5). For \(1/32\le\beta<1/2\), \(b(x,y)\ge0\): the branch
\[
 4(1-x)\min(1/y,16y/(1/2-x)^2)
\]
in \(b/(xy)+8\) is either \(>8\) or at least \(256y\), and the other branch exchanges x,y. Therefore
\[
 \sum_{t\ {\rm prime}}(-\mathcal H_t)_+=o(1),
 \qquad \sum_{\Omega(t)=2,\ \beta\ge1/32}(\mathcal H_t)_+=o(1).         \tag{7}
\]

In fact the possible aggregate positive part over **all** two-prime cores is at most \(.010444\) in limsup. For \(\beta<1/32\), \(R_t\le[1_{t\mid n}|C_t(n/t)|]\). Use (7) of R97h for this upper bound, first with \(x>\epsilon\) and then (5). This gives at most \(8\int_{\beta<1/32} b_-/H_t\,dx\,dy/(xy)\), at most **four times** the adverse receipt \(26108459174\cdot10^{-13}\) there.

For each fixed \(k\ge3\), using the additional actual lower inputs of L1,
\[
 \liminf_X \sum_{t\ {\rm prime}}\mathcal H_t
    \ \ge\ 4\int_0^{1/4} c(v)\,dv=.4778 .                              \tag{8}
\]
Indeed if \(v_t<1/4\) the L1 quotient P or \(P_2\) with all prime factors \(>X^\zeta\) gives \(\Omega(n)\le3\le k\), \(W_t=1\) since \(\zeta>h_t/4\). Apply L1 first on \(v_t>\epsilon\); \(\mu^2(n)=1\), \(P^-(n)>Y\) are automatic for those rows eventually. The harmonic p-density times \(4v_t(1-v_t)/(1-v_t)\) is \(4\,dv_t\). Nonnegativity permits exhaustion.

For every fixed \(k\ge4\), the **entire** two-prime-core block, including its full arrows and all \(\beta\), satisfies
\[
                    \limsup_X\sum_{\Omega(t)=2}\mathcal H_t<-.23409 .  \tag{9}
\]
On \(\beta<1/4\), L1 forces the same true P or \(P_2\) quotient, now \(\Omega(n)\le4\le k\). Formula (3) therefore charges the favorable \(b_+\) at least the R97h A–D lower sum \(2445337422339\cdot10^{-13}\) in liminf. Again one first works on \(x>\epsilon\) and then exhausts. Subtracting the adverse upper price just proved gives \(2340903585643\cdot10^{-13}>.23409\). The larger \(\beta\) cannot cost a positive constant by (7).

At k=3 the two-prime cofactor can give \(\Omega(n)=4=k+1\), where the extra maximum-prime condition in (3) is essential. Thus (9) is **not** asserted then. R97h for k=3 uses only specified arrows, not all of them. For \(k\ge4\), even if the newly signed block is taken out, the low sharp five-prime order and the other core groups still have to be controlled. Neither the sign statements nor the bounded grouped norm (2) give the missing twin lower bound. Do not add these prices to each other: (8) and (9) concern opposite directions of estimate and R97h uses different summands.
