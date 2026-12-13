# Joint-frequency cancellation through the single Möbius cutoff .4867

**Internal paper argument, not a gap bound.** This refines the signed test in [trial37.md](trial37.md) using the mixed-support geometry in [kl2-hb.md](kl2-hb.md). All estimates here permit a different primitive class for each modulus. No averaged estimate beyond the classical prime-modulus Weil bound is needed for the single-free-factor part. The separate two-free-factor part retains its published input. Neither part bounds the full remaining signed functional.

## 1. Statement and subtraction

For fixed $w$, let $Q=Wq$ run through the actual support of (8) in trial37.md, even before excluding its MPZ subfamily. Use the same notation $\Delta_Q(F;a)$ as in kl2-hb.md. Put
\[
 A=.4867,\quad B=.235,\quad \mu_A=\mu\mathbf1_{d\le X^A},\quad
 \mu^+=\mu-\mu_A,\qquad L_2=\mathbf1*\log,
\]
where $\mathbf1$ is the constant arithmetic function and $*$ denotes Dirichlet convolution. Then for every fixed $C,J>0$,
\[
 \sum_{Q}\tau(Q)^C\max_{(a,Q)=1}|\Delta_Q(\mu_A*\log;a)|
      \ll_{w,C,J} X(\log X)^{-J}.                                                \tag{1}
\]
In particular, in the exact **signed** test (9) of trial37.md, $\Lambda$ may be replaced by
\[
 \mathcal R=
  \bigl(\mu^+*\mu^+ -(\mu_A*\mu_A)\mathbf1_{m>X^B}\bigr)*L_2.                       \tag{2}
\]
Indeed $\mu*\mathbf1=\epsilon$ (the convolution identity), so
\[
 \Lambda=2\mu_A*\log - ((\mu_A*\mu_A)\mathbf1_{m\le X^B})*L_2+\mathcal R .
\]
This is exact without a mixed short–long term. The middle summand is paid by kl2-hb.md §§2–5 since its multiplier is bounded by $\tau(m)$. The divisor power and arbitrary log saving absorb the collected coefficient bounds in trial37.md §4 at fixed $w$. The cutoff $A$ may also be lowered to any fixed positive value.

The positive prefactor in the first term of (2) leaves two Möbius arguments $d,e>X^{.4867}$ and a residual product $uv\le2X^{.0266}$; this is not a pointwise positive function. The second term has $d,e\le X^{.4867}$ but $de>X^{.235}$, so $\max(d,e)>X^{.1175}$. Only the discrepancies of these two signed families together are left by this particular subtraction. The trial's denominator, BV companion square and one-sided threshold have not changed.

## 2. Completion and decomposition

Write $Q=X^s=WD_0E_0$ with $D_0\le X^{.29}$, $E_0\le X^{.2499}$, $W\le X^{.00001}$ and $P^+(Q)\le X^{.13}$ as in kl2-hb.md §2. All moduli are squarefree and $.4999\le s\le.53992$. Each primitive class $a$ is held fixed throughout the multiplier sum at a given $Q$.

The range $d\le X^{.459}$ follows by floor counting and partial summation, since $.459+.53992<1$. For $d\asymp X^D$, $.459\le D\le A$, retain the exact cutoff in $d$. Smooth the outer interval on an arbitrarily narrow inverse-log relative scale, separate it by Mellin inversion and use a smooth dyadic partition in the free variable $\ell$ as in kl2-hb.md §5. The total endpoints and Mellin tails have arbitrarily high logarithmic saving by that argument with the same divisor bounds. The resulting weights in $d$ are multiplicative twists of frequency at most a fixed log power, and the smooth weights in $\ell$ at scale $T\asymp X^{1-D}$ include its logarithm. All their fixed-order derivatives after dilation cost $X^{o(1)}$.

Put $H=Q/T\asymp X^{s+D-1}$. Poisson summation on $\ell\equiv a\bar d\bmod Q$ for $(d,Q)=1$ subtracting the coprime mean gives, up to arbitrary power-saving tails,
\[
 \frac1H\sum_{0<|h|\le H X^\varepsilon}c_h
 \sum_{\substack{d\asymp X^D\\(d,Q)=1}}\mu(d)d^{i\xi}
 \left(e_Q(ah\bar d)-\frac{c_Q(h)}{\varphi(Q)}\right),                          \tag{3}
\]
where $e_Q(t)=\exp(2\pi i t/Q)$, $\bar d$ denotes a modular inverse, $c_h$ is a bounded-up-to-log-powers Fourier weight independent of $d$, and $c_Q(h)$ is a Ramanujan sum. The zero frequency cancels exactly. If the frequency range is empty there is nothing to do. Otherwise use $|c_Q(h)|\le (h,Q)$ and $\sum_{1\le h\le Z}(h,Q)\le Z\tau(Q)$ to pay the mean term at cost $X^{D+\varepsilon+o(1)}$ after summing the dyadic moduli. In what follows $\varepsilon>0$ may be taken arbitrarily small; the displayed exponents omit $O(\varepsilon)+o(1)$ losses.

For the oscillatory terms write $U=X^{.04}$, $\mu_0=\mu\mathbf1_{d\le U}$ and $\mu_1=\mu-\mu_0$. Use the exact identity
\[
 \mu=2\mu_0-\mu_0*\mu_0*\mathbf1+\mu_1*\mu_1*\mathbf1 .
\]
The first summand vanishes here. In the second, fix the short pair of product at most $X^{.08}$. The remaining variable runs over an interval of length $O(X^D)\le Q$ for large $X$. We use the elementary completion estimate for squarefree $g$ and an interval of length $O(g)$:
\[
 \left|\sum_{\substack{n\in I\\(n,g)=1}}e_g(b\bar n)\right|
    \ll X^{o(1)}\sqrt{g(b,g)} \qquad(g\le X).                                    \tag{4}
\]
Indeed additive completion costs $O(\log(2g))$ in normalized Fourier $\ell^1$ norm. At each $p\mid g$, the complete local sum with an additive twist is bounded by $2\sqrt p$ if $p\nmid b$ by the classical Weil bound ([Polymath 8a, Remark 6.10, p. 69](https://arxiv.org/pdf/1402.0811#page=69) for nonzero twist; the zero twist is elementary), otherwise at most $p$. CRT gives (4), including the trivial small prime. Partial summation removes the log-frequency twist. Averaging $\sqrt{(h,Q)}$ as above and summing $Q$ gives total exponent at most $.08+1.5(.53992)=.88988$.

## 3. Retain the Poisson index in the collision count

The last convolution splits as $\mu_1*(\mu_1*\mathbf1)$. Both arguments exceed $U$. Break into dyadic blocks and take the shorter side as $m\asymp M=X^v$ and the longer as $n\asymp N$, $MN\asymp X^D$, $.039\le v\le D/2+o(1)$. Exact interval cutoffs on $mn$ separate at logarithmic cost: shift each integer endpoint to the intervening half-integer, then apply the truncated sine-integral identity of coherent-bridge.md §2 to the log ratio. Arbitrarily large multiplicative twists here act only on arbitrary coefficients, not on a derivative. Thus it suffices to consider
\[
 S=\sum_{\substack{m,n,h\\(mn,Q)=1\\1\le h\le Z}}
  a_m b_n c_h e_Q(ah\overline{mn}),\qquad Z=\lfloor HX^\varepsilon\rfloor,
\]
where the two signs are treated separately and all coefficients have size $X^{o(1)}$. For $f\mid Q$, $g=Q/f$ and $N\ll g$, we have
\[
 |S|\ll X^{o(1)} MN Z\left(\sqrt{f/(M Z)}+\frac{g^{1/4}}{\sqrt N}\right).           \tag{5}
\]
To prove it group $(m,h)$ by $h\bar m\bmod f$. For each class the $f$-phase is independent of the individual pair by CRT. Apply Cauchy–Schwarz in the class and $n$, at cost $fN X^{o(1)}$ in the square. Before expanding the second factor, drop the condition $(n,f)=1$ by nonnegativity, retaining $(n,g)=1$. The other phase uses $\overline f\bmod g$. In an expanded correlation put
\[
 t=hm',\qquad t'=h'm .
\]
Then $f\mid t-t'$ by the class constraint; the numerator of the phase in $\bar n\bmod g$ is $t-t'$ times a unit. Each ordered $(t,t')$ has at most $\tau(t)\tau(t')=X^{o(1)}$ preimages. The exact diagonal costs $O(MZN X^{o(1)})$. For distinct $t,t'\ll MZ$, (4) and
\[
 \sum_{\substack{t,t'\ll MZ,\ t\ne t'\\ f\mid t-t'}}\sqrt{(t-t',g)}
 \ll MZ\sum_{j\mid g}\sqrt j\frac{MZ}{fj}\ll (MZ)^2 f^{-1}X^{o(1)}
\]
give the off-diagonal bound $\sqrt g(MZ)^2 f^{-1}X^{o(1)}$ before the Cauchy cost. Here $(f,g)=1$ and nonzero multiples are counted, so no additive one is needed. This proves (5); in particular $h$ need not be a unit. A per-frequency triangle inequality would forfeit the factor $\sqrt Z$ in the diagonal.

After the $H^{-1}$ in (3) and the dyadic modulus sum, the exponents for $f=X^\alpha$ are
\[
 E_1=(s+D+\alpha-v+1)/2,\qquad E_2=s+D+(s-\alpha)/4-(D-v)/2.                       \tag{6}
\]
Indeed $Z/H\le X^\varepsilon$ and $\sqrt Z/H\le X^{\varepsilon/2}/\sqrt H$, also in the transition at $H=1$.

## 4. A deterministic modulus split giving both strict inequalities

It suffices throughout to take $D=A$, which is worst for both (6) and $N\ll g$. We now show that $\alpha$ may be chosen within the following intervals using just the factors of $Q$; the rightmost endpoints of the $v$-ranges overlap by convention.

|$s$|$v$|interval for $\alpha$|
|---|---|---|
|$.4999$ to $.52$|$.039$ to $.21$|$0$|
|same|$.21$ to $.24335$|$[.065,.13]$|
|$.52$ to $.53992$|$.039$ to $.16$|$0$|
|same|$.16$ to $.183$|$[.04,.13]$|
|same|$.183$ to $.208$|$[.09,.1451]$|
|same|$.208$ to $.225$|$[s/2-.16496+1.1(v-.208),\ .18+(v-.208)/2]$|
|same|$.225$ to $.233$|$[s-.24991-.1505,\ .29-(s-.25)/3]$|
|same|$.233$ to $.24335$|$[a_*,b_*]=[2v+5s+2A-4+.0001,\ v-A-s+1-.0001]$|

Here an atom is a prime's log exponent. For the second and fourth rows, take a single atom at least as large as the required lower bound if possible, otherwise accumulate until first crossing that lower bound. Each atom is at most $.13$.

For the next three rows use a generalization of the elementary subset test of kl2-hb.md. For an interval $[l,h]$ with $h>3l/2>0$ and all atoms at most $h$, assume no subset has mass in $[l,h]$. All atoms are then $<l$. Every minimal subset reaching $l$ consists of two heavy atoms, where heavy means $>h-l$: if the sum is $u>h$, each member exceeds $u-l$ by minimality, so three or more would imply $u<3l/2$. Any pair of heavy atoms has sum $>l$ and hence $>h$. One heavy atom together with all light atoms has mass $<l$ since otherwise it would contain a minimal pair. Thus a group of total mass in $(jl,(j+1)h/2)$ for any integer $j\ge1$ must admit the split: it cannot have at least $j+1$ heavy atoms (sum all the pair inequalities), or at most $j$ of them (total $<jl$).

Put $r=\log_X D_0\in[s-.24991,.29]$, $t=\log_X E_0\in[s-.29001,.2499]$. Apply the test with $j=3$ on $D_0$ in the fifth row, $j=2$ on $E_0$ in the sixth, and $j=3$ on $D_0$ using $[(s-.25)/3,.1505]$ in the seventh, taking the complementary divisor inside $D_0$ in that row. All stated bounds are strict even if either factor is at its limiting mass.

For the last row, suppose there were no subset in $[a_*,b_*]$. Then $D_0$ has none in $[U,V]=[r-b_*,r-a_*]$. Here $V>3U/2>0$, $V>.13$ and $r>3U$, so the preceding minimal-pair argument forces at least four heavy atoms. Take a smallest heavy one, of mass $d$ with
\[
 b_*-a_*<d\le r/4.
\]
Similarly $E_0$ admits no subset in $[t-b_*,t-a_*]$. As $t-a_*>2(t-b_*)$ and $t-a_*>t/3$, its atoms below $t-b_*$ have total less than $t-b_*$ by greedy summation, and there are at most two others. Those others have total $>b_*>.13$, so a largest one has mass $x>b_*/2$. The corner inequalities
\[
 (b_*-a_*)+b_*/2>a_*,\qquad r/4+.13<b_*
\]
show $a_*<d+x<b_*$, a contradiction.

All numerical inequalities in these applications and (6) are affine in $s,v$ and the relevant endpoints, so checking corners suffices. In particular $A-v<s-\alpha$ throughout, and the maximum upper bound in (6) is $39999/40000$. The $o(1)$ scale-change in dyadic endpoints and sufficiently small fixed $\varepsilon$ are absorbed. This proves (1). Run **py -3 -B kl1_check.py** for the rational checks and exact convolution regressions; the script does not verify any analytic theorem.

## 5. Barrier for a direct extension

A real five-colour box blocks a direct extension of (6). Give $D_0$ two primes with log exponents in $(.12988,.12989]$ and one in $(.02950,.02951]$; give $E_0$ two primes in $(.12459,.12460]$. Use five distinct available colours. The total before $W$ lies in $(.53844,.53849]$. The root cell sum is in $16340$–$16343$ and the retained sum in $14076$–$14078$, with positive $F$ throughout, so these choices occur. No selected prime could have been selected twice since $.53844+.02950>.5399$. Hence all terms in this collected coefficient have the same negative sign by the positivity in trial37.md (1); the coefficient is nonzero. For sufficiently large $X$ the prime windows are nonempty by the prime number theorem. At $D=.49$ and $v=.245$, (6) requires $.16220<\alpha<.21656$. But any subset of these five atoms and the wheel has mass $\le.15941$ or $\ge.24918$. This is only a barrier to those two upper bounds, not to a different treatment of the same frequencies or to (1) at higher cutoff.
