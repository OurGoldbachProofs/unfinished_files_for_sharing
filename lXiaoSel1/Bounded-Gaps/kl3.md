# A balanced three-smooth-factor estimate at the full requested modulus size

**Scope.** This is an estimate for genuine smooth summands of a possible Heath–Brown decomposition, *not* a prime-distribution theorem. It uses [DHJ Polymath, *New equidistribution estimates of Zhang type*, Remark 6.10 and Proposition 6.11 (6.12), p. 69](https://arxiv.org/pdf/1402.0811#page=69). Its methods are related to the Type III analysis there. It needs no fixed integer residue; even a maximum inside the sum is allowed here.

## 1. Statement

Let $Q$ be squarefree, $X^{.535}\le Q\le X^{.540}$; this includes the high end of $Q=Wq$ of [trial37.md](trial37.md) for fixed wheel. Let $X^{.333}\le N_i\le X^{.3336}$ and $W_i$ be smooth on $[1/2,2]$, extended smoothly by zero, with derivatives of each fixed order bounded by $X^{o(1)}$. For $a$ primitive modulo $Q$, define
\[
 D(Q,a)=\sum_{n_1,n_2,n_3\in\mathbb Z}\prod_{i=1}^3 W_i(n_i/N_i)
 \left(\mathbf1_{n_1 n_2 n_3\equiv a\bmod Q}-
 \frac{\mathbf1_{(n_1n_2n_3,Q)=1}}{\varphi(Q)}\right).
\]
For positive $m\le X^{.0004}$, replacing the product by $mn_1n_2n_3$ in both indicators gives $D_m(Q,a)=D(Q,a\bar m)$ if $(m,Q)=1$, and zero otherwise. We claim
\[
 \sum_{\substack{Q\text{ as above}\\\exists f\mid Q:\ X^{.039}\le f\le X^{.043}}}
 \ X^{o(1)}\sum_{m\le X^{.0004}}\max_{(a,Q)=1}|D_m(Q,a)|
 \ \ll X^{.99925+o(1)}.                                                        \tag{1}
\]
The $X^{o(1)}$ can be any uniform subpower multiplicity, including fixed divisor powers. A second result for **every** such squarefree $Q$, with no $f$ required: in the Poisson expansion of §2, one can delete at the cost in (1) every nonzero frequency triple in which at least one $|h_i|$ has a prime divisor in $[X^{.021},X^{.043}]$. This second deletion does not claim the unsieved dual remainder is small. The notation $X^{c+o(1)}$ means a bound with every fixed arbitrarily small exponent loss.

## 2. Completion and inactive primes

Put $H_i=Q/N_i$. Poisson in all three variables gives the prefactor $1/(H_1H_2H_3)$ times the sum over integer $h_i$ of $\prod_i\widehat W_i(h_i/H_i)$ against the difference of complete residue sums. Frequencies $|h_i|>H_i X^{\varepsilon}$ can be discarded with arbitrary power saving for each fixed $\varepsilon>0$, by taking enough derivatives.

At $p\mid Q$, use the local additive frequencies $h_i\overline{Q/p}\bmod p$. Write $T_p$ for the complete sum on $uvw=a\bmod p$ and
\[
 U_p=\frac{c_p(h_1)c_p(h_2)c_p(h_3)}{p-1},\quad
 c_p(h)=p\mathbf1_{p\mid h}-1
\]
for its coprime-mean counterpart. If any $p\mid h_i$ then $T_p=U_p$ by elimination of that variable. Otherwise $T_p-U_p=p K_p(h_1h_2h_3)$, where on units
\[
 K_p(t)=\mathrm{Kl}_3(a\overline{Q/p}^{\,3}t;p)+1/(p(p-1)).
\]
Extend by zero off the units. The normalized $\mathrm{Kl}_3(z;p)$ is $p^{-1}\sum_{uvw=z}e_p(u+v+w)$ over nonzero variables. Thus the exact difference of products expands as
\[
 \prod_{p\mid Q}T_p-\prod_{p\mid Q}U_p
   =\sum_{dr=Q,\ d>1} d K_d(h_1h_2h_3)
             \frac{\prod_i c_r(h_i)}{\varphi(r)},                              \tag{2}
\]
with $K_d=\prod_{p\mid d}K_p$ and $c_r=\prod_{p\mid r}c_p$. All contributing $h_i$ are nonzero. The local identities are spot-checked with exact cyclotomic coefficient vectors in kl3_check.py.

We have $|K_d|\ll X^{o(1)}$ and $|c_r(h)|\le(r,h)$. Since $\sum_{0<|h|\le H}(r,h)\ll H\tau(r)$, each $r$ contributes trivially $\ll Qr^{-2}X^{o(1)}$ to $D$. The part $r>X^{.041}$ costs at most
\[
 X^{2(.540)+.0004-2(.041)+o(1)}=X^{.9984+o(1)}
\]
in (1), using $\tau(Q)=X^{o(1)}$. Retain $r\le X^{.041}$.

## 3. A bilinear bound with a modulus split

Suppose $d=d_1d_2$ and $(d_1,d_2)=1$. For $1\le u\le U,\ 1\le v\le V$ and $V\le d_2$ one has
\[
 \left|\sum_{u,v} a_u b_v K_d(uv)\right|
 \ll X^{o(1)}\|a\|_2\|b\|_2
             (d_1 V+U\sqrt{d_2})^{1/2}.                                         \tag{3}
\]
This also applies to signed frequencies by splitting signs and changing the local units. To see this, group $u$ by residue modulo $d_1$, pull $K_{d_1}$ outside each inner $u$-sum, and apply Cauchy in $(v,\text{residue})$. The first squared factor is $\ll d_1 X^{o(1)}\|b\|_2^2$. In the other factor take $u$ coprime to $d$. Diagonal correlations cost $VX^{o(1)}$ per $u$. For distinct $u,u'$ in one class, completion in $v$ modulo $d_2$ gives
\[
 \left|\sum_{v\le V}K_{d_2}(uv)\overline{K_{d_2}(u'v)}\right|
 \ll X^{o(1)}d_2^{1/2}(u-u',d_2)^{1/2}.
\]
Indeed for every complete additive twist each local correlation is $O(\sqrt p)$ by Polymath (6.12), except possibly if $u=u'\bmod p$ with trivial twist, when $O(p)$ suffices. The correction $1/(p(p-1))$ contributes $O(1)$ locally. CRT and the logarithmic Fourier cost for an interval give the displayed bound. The off-diagonal row sum of the gcd factor is $\ll X^{o(1)}U/d_1$: write $u-u'=d_1 k\ne0$, sum $\sum_{e\mid d_2}\sqrt e\lfloor U/(d_1e)\rfloor$, and use coprimality. The symmetric row bound or $2|a_ua_{u'}|\le|a_u|^2+|a_{u'}|^2$ proves (3).

## 4. The modulus-divisor case

Take $d_1=(d,f)$ and $d_2=d/d_1$; then $d_1\le f$ and $d_2\le Q/f$. Let $u=|h_1|,\ v=|h_2h_3|$, with lengths $U=H_1 X^\varepsilon$, $V=H_2H_3X^{2\varepsilon}$. We have $d_2\ge X^{.535-.041-.043}$ and $V\le X^{.414+2\varepsilon}$. Include $c_r$ and the smooth transforms in the coefficients. Since $\sum_{0<h\le H}(r,h)^2\ll X^{o(1)}Hr$ and the multiplicities of products are divisor bounded,
\[
 \|a\|_2^2\ll Ur X^{o(1)},\qquad
 \|b\|_2^2\ll V r^2 X^{o(1)}.
\]
Apply (3), then multiply by $d/(\varphi(r)H_1H_2H_3)$ in (2). The cost per $Q,m,r$ is
\[
 \ll X^{o(1)}Q r^{-1/2}
 \left(\sqrt{f/H_1}+\frac{(Q/f)^{1/4}}{\sqrt{H_2H_3}}\right).                     \tag{4}
\]
Write $s=\log_X Q,\ \alpha=\log_X f,\ t_i=\log_X N_i$. Summing on a dyadic $Q$ band, including the short multiplier, gives the two upper exponents
\[
 \tfrac32s+\tfrac12(t_1+\alpha)+.0004\le.9987,\qquad
 \tfrac54s+\tfrac12(t_2+t_3)-\alpha/4+.0004\le.99925.
\]
Initial $\varepsilon$ losses are arbitrarily small throughout. This proves (1).

## 5. The dual-divisor alternative

For the union of the frequency conditions, assign each triple to the first index meeting the condition, permuting it to index 1. Conditions on previous individual frequencies are bounded unary factors. Write $|h_1|=Pu$ where $P$ is its least prime factor **in the target interval** $[X^{.021},X^{.043}]$; this is unique even with repeated prime powers. Then $P\le P^-_{\rm target}(u)$, where the empty minimum is $+\infty$. Split $P\asymp P_0$ dyadically. Assign $v=P|h_2h_3|$, lengths $U=H_1X^\varepsilon/P_0,\ V=2P_0H_2H_3 X^{2\varepsilon}$. Here $d_1=1$, $d_2=d\ge X^{.494}$ and $V\le X^{.457+3\varepsilon}$.

To justify separation, the integer order indicator $P\le P^-_{\rm target}(u)$ is a finite Fourier series in the difference of the two integers modulo a period larger than twice their range, with coefficient $\ell^1$ cost $O(\log X)$ (replace infinity by a larger integer). For $\widehat W_1(\pm Pu/H_1)$ use Fourier inversion in $\log(Pu/H_1)$ after smooth cutoff to the range $[X^{-2},X^{2}]$ of its argument. Its log derivatives up to order two are $X^{o(1)}$ by Schwartz decay, so its Fourier $L^1$ cost is $X^{o(1)}$ by two integrations by parts. One may keep all $u\le U$ and dispense with the exact inequality $Pu\le H_1X^\varepsilon$: the extra tail has arbitrary power saving. Finally
$c_r(Pu)=c_r(P)c_r(u)/c_r(1)$ if $(P,r)=1$. For $P\mid r$, the exact alternative is
$c_r(Pu)=c_r(u)$ when $P\mid u$ and $c_r(Pu)=-(P-1)c_r(u)$ otherwise. To avoid any coupled divisibility condition, treat each of the $\le\tau(r)$ primes $P\mid r$ separately, with $P$ frozen and the two unary tests on $u$; their extra factor is at most $(P,r)$. This covers all cases with the same norm bounds.

After separation, $\|a\|_2^2\ll UrX^{o(1)}$, $\|b\|_2^2\ll Vr^3X^{o(1)}$ since the second variable now groups three factors. For a frozen $P\mid r$, one may use $(P,r)^2\le P r\ll P_0 r$ in that bound. Therefore there is still no loss in $r$ after multiplication by $d/\varphi(r)$. The analogue of (4) is
\[
 \ll X^{o(1)}Q\left(\sqrt{P_0/H_1}+
           \frac{Q^{1/4}}{\sqrt{P_0H_2H_3}}\right).
\]
The summed exponents are bounded by $.9987$ and $.9985$ since the second now uses $-\alpha/2$ with $\alpha=\log_X P_0\ge.021-o(1)$. This proves the second assertion.

## 6. What this buys, and what it does not

The original coherent residue problem is not needed for these boxes, and the estimates survive all the fixed divisor and polylog losses of the CRT trial. They also pay a smooth three-factor box with a positive number of short labels of **total** size at most $X^{.0004}$ and joint subpower multiplicity. The ordinary unit-coprimality main term was retained throughout. Neither result covers general Type II coefficients. Even within a balanced triple, for a modulus without the designated divisor and three dual frequencies avoiding all the designated primes, neither saving applies. This is a reduction of a genuine potential analytic obstacle, not an evaluation of the full signed functional (9).

Run **py -3 -B kl3_check.py** for the local complete sums at four small primes and exact worst-exponent arithmetic. The reference PDF is pinned as source/polymath8a.pdf, SHA256 f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c.

**Nonempty active upper-box example.** In the physical trial take one prime of exponent $(.04100,.04101]$, two of $(.12400,.12401]$ and two of $(.12450,.12451]$. Use one colour for the four larger primes, one other for the smallest. Put the first three in the root and the last two in the companion: totals in $(.28900,.28903]$ and $(.24900,.24902]$, each individual coordinate below $Ch$. The radial ranges 16325–16329 and 14066–14068 pass the archived trial; use the zero-th summand for the companion. Total exponent exceeds $.53800$, so no prime can be doubly selected; all five-selection CRT terms are negative. This gives a nonempty coloured coefficient family on which (1) applies to the stated balanced three-smooth-factor sums. It does not imply a bound there for the full $\Lambda$ term.
