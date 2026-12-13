# Removing all two-free-factor terms up to multiplier exponent .235

**Status.** This note gives a paper reduction of the actual prime correlation in [trial37.md](trial37.md), using the published complete-sum bound [DHJ Polymath, Proposition 6.11 (6.12), p. 69](https://arxiv.org/pdf/1402.0811#page=69). It does not assume a coloured generalization of Li's theorem or use a stronger prime-gap preprint. This is a partial cancellation estimate, not a proof that the remaining terms have the desired sign.

## 1. What can be removed

Write $\Delta_Q(F;a)$ for the sum of $F(t)$ on a primitive class $a\bmod Q$ in $(X,2X]$ minus its coprime mean on the same interval. Put $z=\sqrt{2X}$ and
\[
 \begin{aligned}
 F_{\rm rem}(t)
 &=2\!\!\sum_{\substack{d\ell=t\\ X^{.459}<d\le z}}\mu(d)\log\ell\\
 &\quad-\!\!\sum_{\substack{d e u v=t\\d,e\le z,\ de>X^{.235}}}
       \mu(d)\mu(e)\log u .                                                   \tag{1}
 \end{aligned}
\]
For every fixed divisor-power loss, on the actual mixed moduli (8) of trial37.md, and also before removing its MPZ subfamily, we have
\[
 \sum_{q}\tau(Wq)^C\max_{(a,Wq)=1}
       |\Delta_{Wq}(\Lambda-F_{\rm rem};a)| \ll_{C,A,w} X(\log X)^{-A}             \tag{2}
\]
for every $A>0$. Therefore the signed inequality (9) in trial37.md is unchanged if $\Lambda$ is replaced by (1). In every remaining convolution at least one original Möbius variable exceeds $X^{.1175}$. This is a restriction on the **original factors**, not merely another name for an arbitrary progression error.

To see the identity underlying this split, let $\mu_z=\mu\mathbf1_{[1,z]}$ and $\mathbf1$ be the constant arithmetic function. Then $\epsilon-\mu_z*\mathbf1$ vanishes through $z$, where $\epsilon$ is the convolution identity. Its convolution square is supported above $2X$. Multiplying the expanded square by $\Lambda$ and using $\mathbf1*\Lambda=\log$ gives, through $2X$,
\[
 \Lambda=2\mu_z*\log-\mu_z*\mu_z*\mathbf1*\log .
\]
The first part removed from (1) has $d\le X^{.459}$. If $(d,Q)>1$ it contributes zero in both sums. Otherwise the log-weighted arithmetic progression in $\ell$ and the coprime mean differ by $O(X^{o(1)})$ by floor counting and partial summation. The total exponent is at most $.53992+.459=.99892$. It remains to prove (2) for the two-free-factor sum with $m=de\le X^{.235}$, with coefficients $|\sum_{de=m}\mu_z(d)\mu_z(e)|\le\tau(m)$. The proof in fact allows arbitrary subpower coefficients in this sum.

## 2. The geometry forced by the two supports

Each selected squarefree mixed modulus in (4), (6) of trial37.md has the form
\[
 Q=Wq=WD E,\qquad D\le X^{.29},\quad E\le X^{.2499},\quad
   (D,E)=1,\quad P^+(Q)\le X^{.13}.
\]
Indeed assign each selected prime to the first label if it participates in the selected first-side indicator, otherwise to the second. A double selection goes to the first only. Thus $D,E$ divide the respective root products. Only moduli with nonzero mixed coefficient are meant; a superset in (8) with coefficient zero can be omitted. Take $W\le X^{.00001}$, valid for fixed $w$ at large $X$. Write $Q=X^s$, $.4999<s\le.53992$.

* If $s\le.520$, a divisor $f\mid Q$ has exponent $\alpha\in[.04,.17]$: multiply primes up to first crossing $.04$.
* If $s>.520$, some $f\mid D$ has $\alpha\in[.09,.1451]$.

For the latter, the sum $r$ of the prime exponents of $D$ lies in $(.27009,.29]$. Put $a=.09,\ b=.1451$. Suppose no subset sum is in $[a,b]$. Every atom is $<a$ since each is $\le.13<b$. A minimal subset crossing $a$ has total $v>b$ and each atom exceeds $v-a$. Its cardinality cannot be $\ge3$: then $v<3a/2<b$. So it is a pair of atoms each $>b-a$. Call those atoms above $b-a$ heavy, all others light. Any two heavy atoms sum to $>2(b-a)>a$ and therefore $>b$. Four heavy atoms would exceed $2b>.29$. On the other hand, any one heavy atom together with all light ones has total below $a$, since it contains no minimal crossing pair. There is at least one heavy pair by the total size. With at most three heavy atoms, the total is $<3a=.27$, also impossible. This proves the claimed split without any dense-divisibility hypothesis.

## 3. Two-variable completion

First take smooth weights $W_i$ at dyadic scales $N_i$, supported on $[1/2,2]$ after rescaling, with all fixed-order derivative bounds $X^{o(1)}$. Work on $m\asymp M=X^\gamma$, $\gamma\le.235$, with $MN_1N_2\asymp X$. Logarithmic factors can be absorbed in the weights. The claim is uniform in each primitive $a\bmod Q$, **held fixed across the multiplier sum for a given $Q$**. Ignore $(m,Q)>1$. Put $H_i=Q/N_i$. The discrepancy of $m u v=a\bmod Q$ with its coprime mean, for fixed $m$, equals
\[
 \frac1{H_1H_2}\sum_{h_1,h_2}\widehat W_1(h_1/H_1)\widehat W_2(h_2/H_2)
 \sum_{\substack{dr=Q\\d>1}} \sqrt d\,K_d(\bar m h_1 h_2)
                       \frac{c_r(h_1)c_r(h_2)}{\varphi(r)},                     \tag{3}
\]
where $c_r(h)=\prod_{p\mid r}(p\mathbf1_{p\mid h}-1)$. The kernel is the product over $p\mid d$ of
\[
 K_p(t)=\mathrm{Kl}_2(a\overline{Q/p}^{\,2}t;p)-\frac1{\sqrt p(p-1)}
\]
on units, extended by zero on nonunits. Here $\mathrm{Kl}_2(u;p)=p^{-1/2}\sum_{xy=u}e_p(x+y)$ on nonzero residues. For verification: at a prime $p\mid Q$, if either frequency vanishes modulo $p$, the complete product-constrained sum equals $c_p(h_1)c_p(h_2)/(p-1)$; otherwise it is the normalized Kloosterman sum times $\sqrt p$. Expand the difference of the two global products by choosing their local differences on the nonempty active set $p\mid d$. This proves (3) by CRT and Poisson. In particular $h_1,h_2\ne0$. Truncate to $|h_i|\le H_i X^\varepsilon$ with arbitrary power-saving tails by smoothness; if a range is then empty the estimate is immediate.

Since $\sum_{0<h\le H}(r,h)\ll H\tau(r)$ and the kernels are subpower bounded, the cost per $Q,m,r$ is trivially $X^{o(1)}\sqrt Q/r^{3/2}$. Summing $r>X^{.04}$, with at most $\tau(Q)$ choices, costs at most $X^{.98488+o(1)}$ overall since $1.5(.53992)+.235-1.5(.04)=.98488$. The harmless $\varepsilon$ in truncation is taken arbitrarily small.

## 4. The multiplier is an inverse frequency, not an absolute loss

For $r\le X^{.04}$ let $d_1=(d,f)$ and $d_2=d/d_1$. Then $d_1\le f$, $d_2\le Q/f$ and $d_2\ge Q/(rf)$. Group $|h_1 h_2|=v$ with lengths $V\asymp H_1H_2 X^{2\varepsilon}\asymp(Q^2 M/X)X^{2\varepsilon}$. Split the signs. In both bands $V\le d_2$ since $s+\gamma+.04+\alpha<1$ with fixed slack. The grouped coefficients $b_v$ including Ramanujan factors satisfy
\[
 \|b\|_2^2\ll V r^2 X^{o(1)}
\]
by the divisor bound on representations and $\sum_{0<h\le H}(r,h)^2\ll Hr\tau(r)$. For arbitrary $X^{o(1)}$-bounded coefficients $a_m$ on $m\asymp M$ coprime to $Q$,
\[
 \left|\sum_{m,v}a_m b_v K_d(\bar m v)\right|
 \ll X^{o(1)} \|a\|_2\|b\|_2
     (d_1 V+M\sqrt{d_2})^{1/2}.                                             \tag{4}
\]
Here a restriction to subintervals of the $m$-range is allowed. For completeness, group $m\bmod d_1$, then Cauchy over the group and $v$. The $K_{d_1}$ factor gives at most $X^{o(1)}d_1\|b\|_2^2$ in the first squared factor. The remaining diagonal costs $V X^{o(1)}$ per $m$. For distinct $m,m'$ in a group, completion of the $v$ interval modulo $d_2$ and Polymath (6.12) with $k=2$ bound the correlation by
$X^{o(1)}\sqrt{d_2}\sqrt{(m-m',d_2)}$. At each prime the exceptional ratio is 1 exactly when $m=m'\bmod p$ because both are units; corrections in $K_p$ are harmless. The off-diagonal row sum of $\sqrt{(m-m',d_2)}$ is $\ll(M/d_1)X^{o(1)}$, by writing $m-m'=d_1 t\ne0$ and summing divisor multiples. The symmetric row bound proves (4).

Multiplying (4) by the factor $\sqrt d/(\varphi(r)H_1H_2)$ in (3) costs per $Q,r$ at most
\[
 X^{o(1)}\frac{M\sqrt Q}{\sqrt r}
     \left(\sqrt{f/M}+\frac{(Q/f)^{1/4}}{\sqrt{H_1H_2}}\right).
\]
The total exponents after a dyadic modulus sum are at most
\[
 E_1=\frac{3s+\gamma+\alpha}{2},\qquad
 E_2=\frac{3s+2\gamma+2-\alpha}{4}.
\]
Using the two bands above gives respectively $(.9825,.9975)$ and $(.99993,.99994)$ as upper bounds. This is a genuine power saving before converting back to the sharp interval.

## 5. Sharp products and cost of endpoints

For (2), smooth the cutoff of $(X,2X]$ on relative scale $(\log X)^{-B}$ with arbitrarily large fixed $B$. The boundary costs $\ll X(\log X)^{-A}$ in the weighted modulus sum by the following elementary bound. For $t\le3X$ and each fixed $C_1$, one has
\[
 \tau(t)^{C_1}\ll_{C_1}\sum_{\substack{\ell\mid t\\\ell\le X^{.4}}}
                 \tau(\ell)^{C_2}
\]
for a fixed $C_2$: leave aside at most two prime factors above $X^{.4}$ and pack the others greedily into consecutive products at most $X^{.4}$. Every pair of adjacent completed products exceeds $X^{.4}$ when multiplied, so there are only a bounded number of products. Use submultiplicativity and take the largest divisor count among them, including 1. For $(a,Q)=1$, only $(\ell,Q)=1$ occurs in counting a boundary progression. Its cost at fixed $\ell$ is $O(X(\log X)^{-B}/(\ell Q)+1)$, and the first term absorbs the second since $\ell Q\le X^{.93992}$. The same bound holds for the average of primitive classes. Summing with fixed divisor powers loses only a fixed log power. This applies also to the convolution multiplicity and log weight.

On the interior use a smooth dyadic partition in $u,v$, keeping $m$ in dyadic blocks with its original sharp restrictions. The smooth function of $muv/X$ separates by Mellin inversion at a cost $(\log X)^{O_B(1)}$ up to an arbitrary log-saving residual: the function of $\log(muv/X)$ has derivatives of order $j$ bounded by $O_j((\log X)^{Bj})$, hence frequencies above $(\log X)^{2B+2}$ contribute arbitrarily small log powers by enough integrations by parts. The same progression counting argument on the whole scale absorbs this residual. Retain only dyadic blocks where $MN_1N_2\asymp X$; smooth dyadic factors with the resulting multiplicative twists have the derivative bounds used in §3. This finishes (2).

## 6. Actual residual and scope

The denominator, BV companion square and precise threshold in trial37.md remain unchanged. Equation (2) pays a part of $\Lambda$ on the **entire trial**, not just on well-chosen coherent residues or on a model. In the second sum of (1) the condition $de>X^{.235}$ forces $\max(d,e)>X^{.1175}$; splitting by the larger factor isolates a Möbius variable up to $\sqrt{2X}$. It is still not known here how to bound the true signed collection of these terms. There is no assertion that a new exponent of distribution has been proved for primes. The previous three-factor notes are alternative components, not additional automatic subtractions from (1).

Run **py -3 -B kl2_check.py**. It checks the two geometric bands and rational worst-case powers, the local Fourier identities at five primes, and the exact logarithmic-vector identity on five sample intervals. This does not substitute for independent analytic review.
