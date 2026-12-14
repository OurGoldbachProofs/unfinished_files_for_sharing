# R97-L28 · From witnesses to actual rows: the centre cluster law

**Scope.** Fixed shift, true output prime, squarefree input of growing order. Uses [L26](incidence-law.md), including the upstream Hughes v1 Theorem 12 in its stated range. This is a distributional statement at composite orders, not a lower bound for twins. We distinguish the law seen by a witness from the law of a row. In particular a multiplicity must be removed **inside** the expectation.

## 1. Result

Use L26 notation \(L=\log X,\ \ell=\log L,\ h=2\) or \(-2\) fixed, \(H=\mathfrak S_2 X/L^2\), \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\), \(I_j=1_{\mu^2(n)=1,\Omega(n)=j}\). Put \(p=P^-(n)\), \(A^\#=\#\{d\mid n/p:\sqrt n/p<d<\sqrt n\}\), \(A=\sum_d\mu(d)\) on those witnesses. On this support \(A=\sum_{d\mid n,\ d<\sqrt n}\mu(d)\) by pairing at p. Complementation gives even \(A^\#\) and \(A=0\) if j is even. Fix \(1/2<\alpha<\beta<1\) and take any \(\alpha\ell\le j\le\beta\ell\).

On \((0,\infty)\) take a Poisson point process \((s_i)\) of intensity \(ds\); independently assign signs \(\sigma_i=\pm1\) with probability \(1/2\) each. Take \(w\) uniform in \((0,1)\) and a fair sign \(\epsilon\), independent of everything else. Include the empty set, and use finite subsets only:
\[
   \mathcal F=\{F:w-1<\textstyle\sum_{i\in F}\sigma_i e^{s_i}<w\},
   \qquad N=\#\mathcal F,\quad R=\sum_{F\in\mathcal F}(-1)^{|F|}.
\]
We show \(1\le N<\infty\) almost surely. Uniformly over all functions \(|f|\le1\) of two integer arguments,
\[
 \boxed{\quad 2^{-j}[I_j1_{A^\#>0} f(A^\#/2,A/2)]
   =\frac{e^{-\gamma_E}}{2\pi}\,
     {\bf E}\frac{ f(N,1_{j\ {\rm odd}}\epsilon R)}{N}+o(1).\quad}       \tag{1}
\]
Moreover the same holds with \(f\) multiplied by its first argument, still uniformly. In particular the following are true on this growing-order sample:
\[
\begin{split}
 2^{-j}[I_j 1_{A^\#=2,\,A=2b}]&\longrightarrow
            \frac{e^{-\gamma_E}}{4\pi}\Pr(N=1)
           \qquad (j\ {\rm odd},\ b=\pm1),\\
 2^{-j}[I_j |A|]&=\frac{e^{-\gamma_E}}\pi
             1_{j\ {\rm odd}}\ {\bf E}\frac{|R|}{N}+o(1).
\end{split}                                                          \tag{2}
\]
Here \(0<\Pr(N=1)<1\) and \(0<{\bf E}|R|/N<1\), where the expectation is of the ratio. This does not require an estimate on \({\bf E}N\).

## 2. Finite changes near the least prime

Use the incidence measure of L26: charge every ordered witness d the mass \(2^{-j}/H\) on an actual row \(I_j1_{\mathbb P}(n+h)=1\). Its total tends to \(C=e^{-\gamma_E}/\pi\). As there let
\[
 t=\log_Xp,\quad v=\log(1/t),\quad k=j-3,\quad
 w_d=(\tfrac12\log n-\log d)/\log p,\quad 0<w_d<1 .
\]
We may keep \(|v-j|\le\ell^{2/3}\) by L26 §2. For each prime \(l\mid n/p\) define \(s_l=\log(\log l/\log p)>0\) and \(\sigma_l=1-2\,1_{l\mid d}\). If a subset F of these labels changes side then the new divisor is valid exactly when
\[
             w_d-1<\sum_{l\in F}\sigma_l e^{s_l}<w_d.                  \tag{3}
\]
Its Möbius sign is \(\mu(d)(-1)^{|F|}\). Fix an integer \(M\ge1\). Use only labels with \(s_l<M\) in (3) and denote the count and alternating sum by \(N_{M,d},R_{M,d}\). The process with \(s_i<M\) gives \(N_M,R_M\).

Under the incidence measure,
\[
         (N_{M,d},R_{M,d},\mu(d))\ \Rightarrow\
                   C\,{\cal L}(N_M,R_M,\epsilon)                      \tag{4}
\]
in total variation for each fixed M, using the notation of convergence of finite measures. We give the extension of the argument of L26; (4) is not inferred merely from a marginal law.

First mark \(q\mid d,\ r\mid n/(pd)\) with weight \(4\log_X q\log_X r\), both \(>X^\delta\); removing this restriction at the end costs \(o_{\delta\downarrow0}(1)+o_{X;\delta}(1)\) by L26 §2. For these marks write \(G=n/(pqr)\); k labels remain. The following absolute upper bound is useful for any event E specified by p, the remaining labels and their assigned sides (not the pivots). On the central v range its marked incidence cost is
\[
       \ll_\delta \frac1{2^j k!}\sum_p\frac t p
        \sum_{\substack{p<l_1,\ldots,l_k\le X\\l_i\ {\rm prime}}}
        \frac{\sum_{\sigma\in\{\pm1\}^k}1_E}{l_1\cdots l_k}.             \tag{5}
\]
Indeed at fixed G and assignment the q reciprocal interval in \(\log_X q\) has width \(t+O(1/L)\), so costs \(O_\delta(t)\) by Mertens. For \(Y=X/(pGq)\ge X^\delta/2\) the two-root upper sieve of L25 gives \(\ll_\delta Y/L^2\) for \(r,pGqr+h\) prime in this window. The odd singular factors of \(pGq\) are uniformly bounded since all primes are at least p and \(j=O(\ell)\). Drop distinctness only after this bound. The unrestricted right side is bounded up to a constant depending on \(\delta\), by the final Gamma computation of L26. Conditionally on p it uses k independent reciprocal draws and fair sides. The mean count of \(s_l<M\) is \(M+o(1)\) uniformly in central p, because \(k/v\to1\). We may therefore restrict to at most B such labels, taking B large **after** fixing M and \(\delta\). This costs \(O_\delta((1+M)/B)\).

Now repeat L26 §3 with the same first K occupied Hughes bands above \(\log l\ge L^{\theta_0}\), \(1-\alpha<\theta_0<1/2\), and \(n=ag\). All the labels in (3) being tested satisfy \(\log l\le e^M\log p<L^{\theta_0}\), so they, p and both pivots are in g. After assignment of the K chosen band primes the sign \(\mu(d)\) and the list of endpoints in (3) are functions of g. An indicator of a value of the three statistics in (4) with this truncation is a union of at most \(2^{B+1}+1\) disjoint intervals in \(w_d\), up to endpoints. No valid division has equality in (3), as n is squarefree. The L26 Fourier traps apply to each interval even with these g-dependent endpoints. The cost at this fixed B is only a bounded multiplier. Thus the model computation (4) there is unchanged except that \(u_m\) is replaced by the Lebesgue length in \(0<w<1\) passing the test for this particular list and assignment. This follows directly by Mertens on the q interval: every endpoint costs \(O(1/L)=o(t)\). No extra average over shifts is taken.

For clarity, at fixed central p and \(m=\Omega(d)-1\) with \(|m-k/2|\le k^{2/3}\), the model has m reciprocal draws on one side and \(k-m\) on the other. On \(0<s<M\) the counts converge to independent Poisson variables of means \(M/2\), since each draw falls there with probability \((M+o(1))/v\). Given these counts the locations converge to independent uniforms by Mertens. The remaining draws are independent on \(M<s<v\), hence as in L26 §4 each side's macroscopic sum is asymptotically below \(1/2-\delta\) with probability
\[
   \frac{e^{-\gamma_E/2}}{\Gamma(3/2)}\sqrt{1/2-\delta}.
\]
Indeed the omitted B labels cost \(O_B(e^M t)\), while \((m-O(B))/(v-M)\to1/2\) and likewise on the other side; the limiting cuts have no atoms. The lengths of the gap tests converge since their boundaries have zero measure under the independent uniform w. All these limits are uniform in such m and p by taking arbitrary sequences. Finally \(\mu(d)=(-1)^{m+1}\); the binomial \({\rm Bin}(k,1/2)\) gives exactly equal parity masses for \(k\ge1\), and the discarded tail is \(o(1)\). Thus the sign is asymptotically independent of the local list. The total normalization is that of L26; take B to infinity and then \(\delta\) down to zero. Finite B gives finite support for the statistics, so the truncation proves (4) in total variation.

## 3. Why all other divisions can be recovered this way

Keep the marked q,r and central v first. For each unordered valid split orient its divisor to contain q. There are \(A^\#/2\) such divisors; this avoids counting a global complement as a large change. The following two exceptional situations have vanishing cost in the iterated limits.

* **The new divisor also contains r.** Its complement is then a subset of G of exponent in \((1/2-t,1/2+O(1/L))\), using roughened endpoints. At least one of its k labels has exponent \(>1/(3k)\). Under the reciprocal draws of (5), for each subset and choice of that label, conditional on the others its probability is \(O(kt/v)\), by Mertens on a window of width \(t+O(1/L)\). The total is \(O(2^k k^2t/v)=o(1)\), since \(v=j+o(j)\) and \(\log 2<1\).
* **The new divisor contains q but not r and some changed label has \(s_l\ge M\).** All changes are in G, so necessarily \(|\sum_{l\in F}\sigma_l e^{s_l}|<1\). Group by the largest changed value in \([m,m+1)\) for integer \(m\ge M\). The number of available points below \(m+1\) under (5) is binomial of mean at most \(1.05(m+1)\) for large X, uniformly up to the last bin \(m\le v\), by Mertens and \(k/v\to1\). A Chernoff bound makes the probability of more than \(1.25(m+1)\) at most \(O(e^{-c_1m})\) for an absolute \(c_1>0\). Otherwise condition on all draws except a designated largest changed label, allowing at most \(2^{1.25(m+1)}\) choices of the others below \(m+1\). For each choice that last label must have \(\log_X l\ge t e^m\) and lie in a window of width \(2t\). Its conditional probability is \(O(e^{-m}/v)\): the Mertens endpoint error before normalization is \(O(1/(Lte^m))\), not merely an error at p. There are k choices of the last label. Summing gives \(O(e^{-c_2M})\) for some absolute \(c_2>0\), since \(1.25\log2<1\). In this conditional count we discard a configuration of the other draws if they already exceed the occupancy cap, and otherwise ignore the cap on inserting the last label. No independence conditioned on the cap is needed.

The first term is \(o_{X;\delta}(1)\) in incidence cost and the second is \(O_\delta(e^{-c_2M})\). For the limiting Poisson process the second argument is the same: use the Poisson count, and integrate a designated point over \([m,m+1)\) with intensity \(ds\) and the other points independently, by expanding the finite Poisson law (choosing one point changes \(1/n!\) to \(1/(n-1)!\)). It follows that only finitely many subsets have absolute signed sum below 1 almost surely, and \(N_M,R_M\) stabilize. This step controls a **probability**, not an expected number of far changes.

Outside the exceptional cases \(N_{M,d}=A^\#/2\). For odd j both orientations have the same sign, so \(A/2=\mu(d)R_{M,d}\). For even j \(A=0\). These equalities depend only on the original row and witness; marking costs \(o_{\delta\downarrow0}(1)+o_{X;\delta}(1)\) in total. Take the limits X, M, and finally \(\delta\downarrow0\). From (4) the incidence law of \((A^\#/2,A/2)\) is therefore \(C\) times the stated cluster law, with \(o(1)\) error in total variation. Dividing each witness weight by \(A^\#=2N_{M,d}\) on the good set, or equivalently testing the full law by \(f(a,b)/(2a)\), gives (1) and its weighted version.

## 4. Strict inequalities, and what is not proved here

In the limiting process the infimum absolute nonempty signed subset sum is almost surely **positive**: there are only finitely many below 1 and each fixed nonempty sum has no atom at zero. After a gap \((0,B)\), the points past B form an independent copy scaled by \(e^B\) in the sum. For any fixed K one can choose B large enough that this later copy has every nonempty absolute sum \(>K\) with positive probability. Thus one can prescribe finitely many signs and sufficiently small open boxes for \(e^{s_i}\), disallow other points before B, and prevent any interference from the rest by taking K larger than the prescribed total plus 1. Each such prescription has positive probability. With \(w\) near \(1/2\):
* no initial points gives \(N=R=1\);
* two initial points near \(1.2,1.4\) of opposite signs give \(N=R=2\);
* three near \(1.25,2.6,3.85\) with signs \(+,+,-\) give \(N=2,\ R=0\).

The three open examples prove the strict bounds following (2). The argument controls at most one power of the multiplicity; it does not justify replacing a ratio by a ratio of separate expectations. Run `cluster97.py` for exact finite spill, sign and reciprocal-weight checks. Those tests are not proofs of the asymptotic distribution.
