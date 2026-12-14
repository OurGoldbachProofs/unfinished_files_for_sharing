# R97w · Pair before stopping: the square-root window pays for one least-factor integral

**Setup.** Use [R97v](records.md) including its actual-prime scale \([\,]_P\), its two record types and the convention on iterated limits. The analytic inputs are [R97u](nested-transfer.md), [R97t](beyond.md) and the elementary small-end bound R97v (8). No moving-width form of an external distribution estimate is used.

## 1. The improvement

Let
\[
 A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d),\qquad
 S(n)=\prod_{p\le X^c}p^{v_p(n)},\qquad T_j(n)=(p_1(n),\ldots,p_j(n))
\]
with the prime list including repetitions. For either single shift \(h=\pm2\), \([f]_P=H^{-1}\sum_{X<n\le2X,\ n\ {\rm odd}}1_{\mathbb P}(n+h)f(n)\), \(H=\mathfrak S X/(\log X)^2\), as before. Uniformly for small c and integers \(0\le J\le \lfloor1/(24c)\rfloor-1\),
\[
 \boxed{\begin{split}
  \limsup_X\sum_{\omega(s)\le J}\big|[1_{S(n)=s} A(n)]_P\big|
                      &\ll 2^J c^2,\\
  \limsup_X\sum_{j=1}^{J+1}\
      \sum_{\mathbf p:\ X^{d_0}<p_j\le X^c}
              \big|[1_{T_j(n)=\mathbf p} A(n)]_P\big|
                      &\ll 2^J c^2.
 \end{split}}                                                       \tag{1}
\]
Here \(0<d_0<c\) is fixed before X tends to infinity; the constants are absolute, independent of \(J,c,d_0\). The first inequality has **no initial forbidden primes**. It also holds with \(\Omega(s)\) in place of \(\omega(s)\) by restriction. Thus one can take \(J\le(2/\log2-\epsilon)\log(1/c)\) and still have a power tending to zero. These are absolute sums between identities after computing the signed A-sum within each identity. There is no assertion that a fixed order of n can be selected. The empty identity contains precisely the same unseparated \(B_X+J_c(X)\) as in R97t (7), up to repetition errors.

In particular, for any \(0\le r\le r_*<1/2\), with \(0^0=1\),
\[
 \begin{split}
  \limsup_X\sum_s r^{\omega(s)}
      \big|[1_{S(n)=s} A(n)]_P\big|&\ll_{r_*} c^2,\\
  \limsup_X\sum_{j\ge1} r^{j-1}
   \sum_{\mathbf p:\ X^{d_0}<p_j\le X^c}
      \big|[1_{T_j(n)=\mathbf p} A(n)]_P\big|&\ll_{r_*} c^2.
 \end{split}                                                        \tag{2}
\]
The cost in R97v was \(c^{2-6r}\), with the prefix sum over multiple bands stated only for \(r_*<1/3\). To deduce (2), sum the low orders of (1) geometrically. On higher orders of s use R97v (1) at a fixed \(r_*<r'<1/2\), gaining \((r_*/r')^{\lfloor1/(24c)\rfloor}\), which beats every power of c. For the prefix assertion do this first on \(X^{c/2}<p_j\le X^c\), using the **single-band** case of R97v (2) there. Sum the resulting square costs over halving bands down to \(d_0\).

## 2. The pivot is part of the anchor

Temporarily work with \(P^-(n)>X^\sigma\), \(0<\sigma<c/2\) an arbitrary fixed exponent. Repeated prime factors may be removed at a cost tending to zero even with fixed divisor powers. We will send \(\sigma\) down only after the X limit. Read the first \(K\le1/(24c)\) factors through \(X^c\), or all of them if there are fewer; denote their product by s, and their actual endpoint by
\[
 Z=Z(s,K)=
   \begin{cases}P^+(s),&\omega(s)=K,\\X^c,&\omega(s)<K.\end{cases}
\]
This is the stopped record of R97v, now at one fixed K. Set aside the empty s, already paid by R97u §4.

On each other outcome write \(p=P^-(n)=P^-(s)\), \(x=\log_X p\). Pairing the two terms for divisors differing by p gives
\[
               A(n)=
       \sum_{\substack{d'\mid n,\ p\nmid d'\\\sqrt n/p\le d'<\sqrt n}}
                      \mu(d').                                     \tag{3}
\]
For this rough sample replace \(\sqrt n\) by \(\sqrt X\). The price is negligible in the **sum over all outcomes** by the endpoint argument for R97t (9) on the finitely many bands of p above \(X^\sigma\): the records partition the sample. We use (3) before any triangle inequality between divisor coordinates.

The anchor, held fixed in recovering the second sign, is now
\[
      (p,d'),\qquad X^\sigma<p\le X^c,\quad
      \sqrt X/p\le d'<\sqrt X,\quad P^-(d')>p,\quad \mu^2(d')=1 .
\]
Given such an anchor, the base event is \(P^-(n)=p,\ d'\mid n/p\) on squarefree n. Its model in the \(\langle\ ,\ \rangle\) convention (\(L/X\) outside the sum) is
\[
        \frac{V(p^-)}{(p-1)\phi(d')}.
\]
For each anchor the **refined** cells have \(p=P^-(s)\) and
\[
  d'=ut,\qquad u\mid s/p,\quad P^-(t)>Z,\qquad
  M_{K,s,d'}=\widehat\pi_Z(s)/\phi(t),
\]
with \(\widehat\pi_Z(s)\) as in R97v §2. This specifies one model number per admissible cell. It sums to the displayed base measure, by the same product argument, forcing p and excluding the smaller primes. No common factor of s and \(d'\) is counted twice. The sum of the **absolute base discrepancies** over these anchors, multiplied by \(L/\mathfrak S\), is \(O(c^2)\) in limsup: apply the upgraded R97t (9) from R97u §3 on the successive bands of p. The model there has an extra factor \(1-1/p\), harmless with \(p>X^\sigma\). One can impose squarefreeness on the real side at the same negligible cost as above. Thus we need only pay positive discrepancies on the refined cells. Unlike the anchor of R97v, this base cost is already uniform as \(\sigma\) decreases, even before restriction on the number of small marks.

## 3. What the window saves

Write \(D/2<\log_X Z\le D\), \(D=c,c/2,\ldots,\ D\ge\sigma\), \(b=\log_Xs,\ y=\log_Xt\). For fixed s and \(u\mid s/p\), the restriction on t is
\[
               .5-\log_Xu-x\le y<.5-\log_Xu.                         \tag{4}
\]
The **width is x**, not D, also when there are many intermediate primes. In (5) of R97v replace the cost of positive discrepancies in this band by
\[
   \ll D^2 \sum_s
       \frac{2^{\omega(s)-1}(1+b/D)^4}{\phi(s)}
                      \frac{x}{D}+o_{X;c,\sigma}(1).                 \tag{5}
\]
Here and below the small error is after restricting to these fixed cutoffs; the comparison constant on the first term does not depend on them. To justify the replacement, the only modified input in that proof is the per-interval harmonic cost in t. In the same notation
\[
 \chi=.002,\quad
 v=\max(\{0\}\cup\{\log_X q:q\mid t,\ q\le X^\chi,\ q\ {\rm prime}\}),\quad
 l=\left\lfloor(.5-y+v/2-b/2)_+/D\right\rfloor .
\]
For each such l we have \(v\le B=b+2(l+1)D\), and y in (4) is bounded below by \(.5-1/24\). The harmonic mass of squarefree t in (4) is
\[
                       \sum_t\frac1{\phi(t)}
              \ll (x+1/L)(1+l+b/D).                                 \tag{6}
\]
Insert \(\log_X t=\sum_{q\mid t}\log_Xq\). For any fixed remaining product, the prime q has harmonic cost with this log weight \(O(x+1/L)\) by Mertens. The Euler product for the remainder uses only \(X^{D/2}<q\le X^{\min(B,\chi)}\) and \(X^\chi<q\le\sqrt X\), and is \(O(1+B/D)\). If the first interval is empty its factor is 1. This proves (6). Since \(x>\sigma\), this saves at least the required factor \(x/D\) compared with \(D(1+l+b/D)^2\). All base widths, factorial weights, aggregate log savings and the three slot bounds of R97v are unchanged. Choosing u costs at most \(2^{\omega(s)-1}\), since it avoids p. This factor is only used on the positive side. The moving endpoint Z is read from s; the overlying modulus multiplicities remain bounded by fixed divisor powers. This proves (5).

For \(1\le j\le K\),
\[
 \limsup_X\sum_{\substack{\omega(s)=j,\ \mu^2(s)=1\\
              X^\sigma<P^-(s),\ P^+(s)\le X^D}}
     \frac{(1+b/D)^4}{\phi(s)}\,\frac{x}{D}\ll 1                      \tag{7}
\]
with an **absolute** constant. It matters here that the bound not grow exponentially or even polynomially in j. Use \((1+b/D)^4\ll e^{b/D}\); keep the least prime and sum over the rest unordered. The bound in the limit, with a fixed absolute multiplier, is
\[
 \int_\sigma^D e^{x/D}\frac{dx}{D}\,
       \frac{\big(\int_x^D e^{v/D}\,dv/v\big)^{j-1}}{(j-1)!}
 \ \le\ e\int_0^\infty e^{-v}\frac{(v+C)^{j-1}}{(j-1)!}\,dv
 \ \le\ e^{1+C},\qquad C=\int_0^1(e^t-1)\frac{dt}{t}.
\]
Indeed each Mertens limit is taken at fixed \(\sigma,D,j\), and \(v=\log(D/x)\) in the second integral. Without the factor \(x/D\) the integral with lower limit zero would not be bounded. Summing (5) over j and D costs \(O(2^K c^2)\). By the base estimate in §2 and the positive-parts identity this is an **absolute** discrepancy bound over all refined cells and anchors.

The model itself has one more use for (4). Given s, set \(z=\log_X Z,\ a=.5-\log_Xu\). On summing with \(\mu(d')\) the model becomes
\[
 \widehat\pi_Z(s)\sum_{u\mid s/p}\mu(u)
   \left\{\rho(a/z)-\rho((a-x)/z)+o_{X;c,\sigma}(1)\right\},            \tag{8}
\]
by R97v (6), where \(\rho\) is Dickman's function. The arguments are \(\gg1/D\); using \(v\rho'(v)=-\rho(v-1)\) and R97t (6) bounds the difference by \(O_N((x/D)D^N)\) for every fixed N. As \(L\widehat\pi_Z(s)\ll1/(D\phi(s))\) for large X, (7) with \(N=4\) suffices to make (8) negligible at our price after summation. As in R97v, uniformity of the Mertens substitutions is required only at fixed cutoffs; the total mass of the omitted errors is \(o_{X;c,\sigma}(1)\) in H units.

Thus the limsup of the sum of absolute signed A-averages over length-at-most-K stopped records is \(O(2^K c^2)\) on the sample with \(P^->X^\sigma\), uniformly in \(\sigma\).

## 4. Removing the artificial least-factor cutoff

For the first assertion of (1), take \(K=J+1\), and keep only the records of length less than K. For the second, on the band \(X^{c/2}<p_j\le X^c\), take \(K=j\), and use the length-j outcomes. In both cases the lost sample \(P^-(n)\le X^\sigma\) may be bounded absolutely. For complete records in question \(\omega(S)\le J\); on this prefix band \(\omega(S_{c/2})\le j-1\). Hence by R97v (8) at \(r=1/4\), its total contribution for each use is
\[
                        O\big(4^{J} c^{-1}(\sigma/c)^{1/2}\big).
\]
We need no uniformity of this term in J as \(\sigma\downarrow0\): J and c were fixed first. This is where allowing the shared-prime correction and repetitions in that earlier estimate is essential. Let X tend to infinity and then \(\sigma\downarrow0\). For the prefix assertion sum over \(j\le J+1\) and the finitely many halving bands down to \(d_0\), with J still admissible on all smaller scales. Both sums are geometric, proving (1).

For a finite audit of the two anchor laws, the roles of p and u, and the factorial step (7), see [pivot97.py](pivot97.py). These checks do not replace the analytic order of limits.
