## Decision card

| Question | Result |
|---|---|
| Useful local upper? | **Yes.** For the stated physical rectangle, uniformly in even \(N\), \[ S\le \left(0.16+o(1)\right) C_N\frac{UV}{\log U(\log V)^2}. \] Equivalently, since \(UV=\frac35N\), \[ S\le \left(\frac23+o(1)\right)C_N\frac{N}{\log^3N}. \] The \(o(1)\) is uniform in the moving factorization of \(N\). |
| Fixed-\(\ell\) constant | With \(H=V/10\), the sharp asymptotic upper is \[ T_\ell\le (16+o(1))C_N(R_0)\frac{H}{\log^2H}, \] where \(C_N(R_0)\le C_N\) uses only prime divisors of \(N\) not exceeding \(R_0\). Replacing it by \(C_N\) is valid. In the unit \(C_NV/\log^2V\), the constant is \(1.6\). |
| Exceptional-factor shortcut | The \(A+h(s)B\) comparison is valid. The exact active factor is \(\prod_{p\mid N,\ p\le R_0}(p-2)/(p-1)\). Large exceptional primes contribute no hidden error: they are simply absent from \(P^*\), and may be charged afterward by replacing the active product by the full \(C_N\). The factor at \(s=\ell\) is absent here because \(\ell>R_0\). |
| Remainder level | \(R_0=\sqrt H/\log^8H\) is sufficient. Indeed the squarefree remainder is at most \[ eH\frac{(1+\log(R_0^2))^{12}}{\log^{16}H}, \] uniformly in \(\ell,N\). |
| Does this improve a trivial cardinality cap? | **Yes, locally.** The product-cardinality cap is asymptotically \(0.01UV/(\log U\log V)\), while the new bound gains another factor of order \(\log V/C_N\). Since \(C_N\ll(\log\log N)^2\), this is \(o(1)\) relative to the cap uniformly. |
| Whole bad-range covering | Even the mesh-free optimistic integral contributes \[ 4+8\log 2=9.54517\ldots \] in units \(C_NN/\log^2N\). A \(1.1\)-mesh with exact partial bins gives about \(10.93\); an endpoint-safe merged-bin implementation gives at most about \(12.34\). These constants are already too large for a \(1.9728\) comparison on the natural scales. |
| Incidence lower bounds proved here | **None beyond nonnegativity.** No positive lower asymptotic or existence result for the physical prime pairs is proved. This local upper does not establish a new \(1+a\), and no \(G(1.5)\) inference is made. |

The file does not define \(H_N\). Thus the only unconditional comparison is the criterion
\[
10.93\,C_N\frac{N}{\log^2N}\le 1.9728H_N.
\]
If \(H_N=C_NN/\log^2N\), this fails. If \(H_N=N/\log^2N\), it also fails because \(C_N\ge C_2=0.66016\ldots\). No unstated identification of \(H_N\) is used below.

---

# 1. Physical reduction and exact equality

Put
\[
U=N^{2/5},\qquad V=\frac{3N}{5U}=\frac35N^{3/5}.
\]
For
\[
U<\ell\le 1.1U,\qquad V<r\le1.1V,
\]
we have
\[
\ell r>UV=\frac35N>\frac N2
\]
and
\[
\ell r\le 1.21UV=\frac{363}{500}N<N-3
\]
for all sufficiently large \(N\). Moreover \(\ell,r\) are odd, so \(\ell r\) is odd.

Since \(\ell r>N/2\), its only positive multiple below \(N\) is \(\ell r\) itself. Hence
\[
A_{\ell r}
=\sum_{\substack{\ell r\mid n\\ n\ {\rm odd}\\ N/2\le n\le N-3}}
  1_{N-n\ {\rm prime}}
=1_{N-\ell r\ {\rm prime}}.
\]
Therefore the physical observable is exactly
\[
S=\sum_{\ell\in P}\#\{r\in R:N-\ell r\ {\rm prime}\}.
\]

There is one exclusion issue. The sieve count below initially allows prime \(t\mid N\), whereas \(R\) excludes such primes. In the present rectangle this causes no overcount. If \(t\mid N\), then
\[
N-\ell t=t\left(\frac Nt-\ell\right).
\]
Since \(t\le1.1V=\frac{33}{50}N^{3/5}\),
\[
\frac Nt\ge \frac{50}{33}N^{2/5}=\frac{50}{33}U,
\qquad
\ell\le\frac{11}{10}U,
\]
and hence
\[
\frac Nt-\ell\ge
\left(\frac{50}{33}-\frac{11}{10}\right)U
=\frac{137}{330}U>1.
\]
Thus \(N-\ell t\) is composite. Consequently the fixed-\(\ell\) sieve count is exactly the desired count, with no additional large-prime-divisor correction in this rectangle.

---

# 2. Local forbidden classes

Fix \(\ell\in P\), so \(\ell\) is odd and \((\ell,N)=1\). Let
\[
I=(V,1.1V],\qquad H=|I|=\frac V{10}.
\]
For each prime \(s\), define
\[
E_s=\{t:s\mid t\ \text{or}\ s\mid N-\ell t\}.
\]

The forbidden residues are as follows.

### The prime \(2\)

Since \(N\) is even and \(\ell\) is odd,
\[
N-\ell t\equiv t\pmod2.
\]
Thus the two forbidden classes coincide, and
\[
\nu(2)=1.
\]

### Odd primes \(s\mid N\)

Here \(s\ne\ell\), and
\[
N-\ell t\equiv-\ell t\pmod s.
\]
Since \(\ell\) is invertible modulo \(s\), the conditions \(s\mid t\) and \(s\mid N-\ell t\) coincide. Hence
\[
\nu(s)=1.
\]

### The prime \(s=\ell\)

Because \(\ell\nmid N\),
\[
N-\ell t\equiv N\not\equiv0\pmod\ell.
\]
Thus only \(t\equiv0\pmod\ell\) is forbidden:
\[
\nu(\ell)=1.
\]

### Primes \(s\nmid N\ell\)

The two forbidden residues are
\[
t\equiv0\pmod s,
\qquad
t\equiv N\ell^{-1}\pmod s.
\]
They are distinct and nonzero, so
\[
\nu(s)=2.
\]

Thus
\[
\nu_{\ell,N}(s)=
\begin{cases}
1,&s=2,\\
1,&s\mid N\ell,\\
2,&s\nmid N\ell.
\end{cases}
\]
In particular, all collisions have been included. The two forms are not being treated as independent.

For squarefree \(d\mid P^*\), CRT gives exactly
\[
\nu_{\ell,N}(d)=\prod_{s\mid d}\nu_{\ell,N}(s)
\]
distinct residue classes modulo \(d\). Hence, for every real interval \((x,x+H]\),
\[
\#((x,x+H]\cap E_d)
=\frac{\nu_{\ell,N}(d)}dH+e_d,
\qquad |e_d|\le\nu_{\ell,N}(d).
\]
Indeed, each residue class has discrepancy \(<1\) from \(H/d\), uniformly in the endpoints. No endpoint \(O(1)\) has been omitted.

Set
\[
g(s)=\frac{\nu_{\ell,N}(s)}s,\qquad
h_{\ell,N}(s)=\frac{g(s)}{1-g(s)}
=\frac{\nu_{\ell,N}(s)}{s-\nu_{\ell,N}(s)}.
\]
Then
\[
h_{\ell,N}(2)=1,
\]
\[
h_{\ell,N}(s)=\frac1{s-1}
\quad\text{if }s\mid N\ell,\ s>2,
\]
and
\[
h_{\ell,N}(s)=\frac2{s-2}
\quad\text{if }s\nmid N\ell.
\]

---

# 3. Selberg upper bound and the meaning of “equality”

Take \(P^*\) to be all primes at most \(R_0\), where \(R_0\) will be chosen below both \(t\) and \(N-\ell t\). The Selberg upper-bound sieve gives
\[
T_\ell
\le
\frac{H}{J_{\ell,N}(R_0)}
+
\sum_{\substack{d\mid P^*\\d\le R_0^2}}
\tau_3(d)|e_d|,
\]
where
\[
J_{\ell,N}(R_0)
=\sum_{\substack{d\mid P^*\\d\le R_0}}
h_{\ell,N}(d).
\]

In the present rectangle,
\[
t\ge V\asymp N^{3/5},
\]
and
\[
N-\ell t\ge N-\frac{363}{500}N=\frac{137}{500}N.
\]
Thus \(R_0\asymp N^{3/10}/\log^8N\) is below both prime-valued quantities. Hence every actual pair survives all local sieving conditions.

It is important that the sifted set is only an upper-bound superset: a composite \(t\) whose prime factors all exceed \(R_0\), or a composite \(N-\ell t\) of that kind, can also survive. Thus the equality
\[
A_{\ell r}=1_{N-\ell r\ {\rm prime}}
\]
is exact, but equality between the physical count and the fully sifted count is not true and is not used.

---

# 4. Exact exceptional-factor transfer

Define the fixed baseline
\[
\nu_0(2)=1,\qquad \nu_0(s)=2\quad(s>2),
\]
so
\[
h_0(2)=1,\qquad h_0(s)=\frac2{s-2}\quad(s>2).
\]

Let \(s\) be an exceptional odd prime, so
\[
h(s)=\frac1{s-1}<h_0(s)=\frac2{s-2}.
\]
Omit \(s\) from the support and write
\[
A=J_{\text{without }s}(R_0),
\]
\[
B=J_{\text{without }s}(R_0/s).
\]
Every term containing \(s\) is uniquely \(s m\), so
\[
J(R_0)=A+h(s)B,
\qquad
J^{(0)}(R_0)=A+h_0(s)B.
\]
Since the summands are nonnegative,
\[
0\le B\le A.
\]
Writing \(x=B/A\in[0,1]\),
\[
\frac{J^{(0)}(R_0)}{J(R_0)}
=\frac{1+h_0(s)x}{1+h(s)x}.
\]
Its derivative in \(x\) is
\[
\frac{h_0(s)-h(s)}{(1+h(s)x)^2}\ge0.
\]
Therefore
\[
\frac{J^{(0)}(R_0)}{J(R_0)}
\le
\frac{1+h_0(s)}{1+h(s)}
=
\frac{p/(p-2)}{p/(p-1)}
=
\frac{p-1}{p-2},
\]
or equivalently
\[
J(R_0)\ge
\frac{p-2}{p-1}J^{(0)}(R_0).
\]

This telescopes exactly over the active exceptional set. If \(s>R_0\), then \(B=0\): the factor is simply absent. Thus the sharp active transfer is
\[
J_{\ell,N}(R_0)
\ge
J_0(R_0)
\prod_{\substack{p\mid N\\3\le p\le R_0}}
\frac{p-2}{p-1}.
\]
There is no factor at \(p=\ell\) here, because in the present and covering rectangles
\[
\ell\gg R_0.
\]
For example, in the stated rectangle,
\[
\ell\asymp N^{2/5},\qquad R_0\asymp N^{3/10}/\log^8N.
\]

Define
\[
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
=0.6601618158\ldots
\]
and
\[
C_N(R_0)
=
C_2
\prod_{\substack{p\mid N\\3\le p\le R_0}}
\frac{p-1}{p-2}.
\]
Then
\[
J_{\ell,N}(R_0)
\ge
J_0(R_0)\frac{C_2}{C_N(R_0)}.
\]

If one deliberately telescopes over the full exceptional set, including primes larger than \(R_0\) and \(\ell\), one obtains the valid but weaker bound
\[
J_{\ell,N}(R_0)
\ge
J_0(R_0)
\frac{C_2}{C_N}
\frac{\ell-2}{\ell-1}.
\]
Thus
\[
\frac{C_N}{C_2}\frac{\ell-1}{\ell-2}
\]
is the proposed full singular-factor transfer. It is valid as an upper loss, but it is not sharp for the truncated sieve: inactive primes have \(B=0\), not \(B/A\to1\).

---

# 5. Baseline main term

For the baseline,
\[
S_0
=\prod_p
\left(1-\frac{\nu_0(p)}p\right)
\left(1-\frac1p\right)^{-2}.
\]
At \(p=2\),
\[
\left(1-\frac12\right)\left(1-\frac12\right)^{-2}=2.
\]
For odd \(p\),
\[
\left(1-\frac2p\right)\left(1-\frac1p\right)^{-2}
=
1-\frac1{(p-1)^2}.
\]
Hence
\[
S_0=2C_2.
\]
The classical dimension-two asymptotic therefore gives
\[
J_0(R)
=
\left(\frac1{2S_0}+o(1)\right)(\log R)^2
=
\left(\frac1{4C_2}+o(1)\right)(\log R)^2.
\]
Consequently,
\[
\frac1{J_{\ell,N}(R_0)}
\le
\left(\frac{4C_N(R_0)}{(\log R_0)^2}\right)(1+o(1)),
\]
uniformly in \(\ell\) and \(N\). The \(o(1)\) here depends only on \(R_0\), not on the exceptional set.

---

# 6. Explicit remainder and the choice \(C=8\)

Choose
\[
R_0=\frac{\sqrt H}{(\log H)^8},
\qquad
D=R_0^2=\frac{H}{(\log H)^{16}}.
\]
For squarefree \(d\),
\[
\tau_3(d)=3^{\omega(d)},\qquad
\nu_{\ell,N}(d)\le2^{\omega(d)}.
\]
Therefore
\[
\tau_3(d)\nu_{\ell,N}(d)^2
\le 12^{\omega(d)}.
\]
The support restriction \(d\mid P^*\) can only reduce the sum. Thus
\[
\sum_{\substack{d\mid P^*\\d\le D}}
\tau_3(d)|e_d|
\le
\sum_{n\le D}\mu^2(n)12^{\omega(n)}.
\]

For an explicit bound, set
\[
\sigma=1+\frac1{\log D}.
\]
Rankin's argument gives
\[
\sum_{n\le D}\mu^2(n)12^{\omega(n)}
\le
D^\sigma
\prod_p(1+12p^{-\sigma}).
\]
Since
\[
(1-x)^{-12}\ge1+12x,
\]
we have
\[
\prod_p(1+12p^{-\sigma})
\le\zeta(\sigma)^{12}.
\]
Also
\[
\zeta(\sigma)
\le1+\frac1{\sigma-1}
=1+\log D,
\]
and \(D^\sigma=eD\). Hence
\[
\boxed{
\sum_{\substack{d\mid P^*\\d\le D}}
\tau_3(d)|e_d|
\le
eD(1+\log D)^{12}.
}
\]
With \(D=H/\log^{16}H\), this is
\[
\le
eH\frac{(1+\log D)^{12}}{\log^{16}H}
=o\!\left(\frac{H}{\log^2H}\right).
\]
Thus \(C=8\) is explicitly sufficient. No exceptional prime has been inserted into this estimate; it is uniform even for an adversarial primorial \(N\).

---

# 7. A literal finite bound

The preceding main term is asymptotically sharp. For a completely finite, though deliberately coarse, inequality, one can avoid the baseline asymptotic as follows.

For squarefree \(d\),
\[
h_0(d)\ge\frac{2^{\omega(d)}}d,
\]
because equality holds at \(2\), while
\[
\frac2{p-2}>\frac2p
\]
for odd \(p\). Let
\[
F(x)=\sum_{n\le x}\frac{\mu^2(n)2^{\omega(n)}}n.
\]
Its Dirichlet series is
\[
\sum_{n\ge1}\mu^2(n)2^{\omega(n)}n^{-z}
=
\zeta(z)^2G(z),
\]
where
\[
G(z)=\prod_p\left(1-3p^{-2z}+2p^{-3z}\right).
\]
The coefficients of \(G\) are absolutely summable at \(z=1\). Convolving with \(\tau\) and using
\[
\sum_{m\le y}\frac{\tau(m)}m
=
\frac12(\log y)^2+O(\log(2y))
\]
gives an effective expansion. Carrying elementary harmonic-sum bounds with intentionally loose constants yields, for example,
\[
F(x)\ge
\frac{G(1)}{2}(\log x)^2-10^6(\log x+1).
\]

Moreover,
\[
G(1)\ge\frac18.
\]
Indeed the \(p=2\) factor is \(1/2\). For \(p\ge3\),
\[
1-\frac3{p^2}+\frac2{p^3}\ge1-\frac3{p^2}.
\]
The product over primes is at least the product over odd integers. Using
\[
\log(1-x)\ge-\frac{x}{1-x},
\qquad
\sum_{\substack{m\ge3\\m\ {\rm odd}}}\frac1{m^2}
=\frac34\zeta(2)-1<\frac14,
\]
gives
\[
\prod_{\substack{m\ge3\\m\ {\rm odd}}}
\left(1-\frac3{m^2}\right)
\ge e^{-9/8}>\frac14.
\]
Thus \(G(1)\ge1/8\), and consequently
\[
J_0(R)\ge
\frac{(\log R)^2}{16}-10^6(\log R+1).
\]
If
\[
\log R_0\ge 33\,000\,000,
\]
then
\[
J_0(R_0)\ge\frac{(\log R_0)^2}{32}.
\]
Therefore the fully finite local bound is
\[
\boxed{
T_\ell
\le
32\frac{C_N(R_0)}{C_2}\frac{H}{(\log R_0)^2}
+
eH\frac{(1+\log(R_0^2))^{12}}{\log^{16}H}.
}
\]
This is uniform in \(N\). Summing and using the trivial bound
\[
|P|\le 0.1U+1
\]
also gives a literal finite bound for \(S\), without any PNT error constant.

The finite constant \(32\) is much coarser than the asymptotic constant \(4\) in the \((\log R_0)^{-2}\) normalization. It is included only to remove any reliance on an unspecified \(o(1)\).

---

# 8. Sharp local constants

Let
\[
L_H=\log H.
\]
Since
\[
\log R_0=\frac12L_H-8\log L_H,
\]
we have
\[
\frac4{(\log R_0)^2}
=
\frac{16}{L_H^2}
\left(1-\frac{16\log L_H}{L_H}\right)^{-2}.
\]
Therefore
\[
T_\ell
\le
\left(16+o(1)\right)
C_N(R_0)\frac{H}{\log^2H}.
\]
Since \(C_N(R_0)\le C_N\),
\[
T_\ell
\le
\left(16+o(1)\right)
C_N\frac{H}{\log^2H}.
\]
Here \(H=V/10\), so in the unit \(C_NV/\log^2V\),
\[
T_\ell
\le
\left(1.6+o(1)\right)
C_N\frac{V}{(\log V)^2}.
\]

The PNT on the fixed-ratio interval gives
\[
|P|
=
\#\{p:U<p\le1.1U\}
=
\left(0.1+o(1)\right)\frac{U}{\log U}.
\]
Removing prime divisors of \(N\) changes this by at most
\[
\omega(N)\ll\log N,
\]
which is negligible compared with \(U/\log U\).

Summing the uniform fixed-\(\ell\) estimate gives
\[
S
\le
\left(16\cdot0.1\cdot0.1+o(1)\right)
C_N\frac{UV}{\log U(\log V)^2}.
\]
Thus
\[
\boxed{
S\le
\left(0.16+o(1)\right)
C_N\frac{UV}{\log U(\log V)^2}.
}
\]

For the second normalization,
\[
UV=\frac35N,
\qquad
\log U=\frac25\log N,
\qquad
\log V=\frac35\log N+O(1).
\]
Hence
\[
0.16\,\frac{UV}{\log U(\log V)^2}
\sim
\frac{4}{25}\cdot\frac35\cdot
\frac{125}{18}\frac{N}{\log^3N}
=
\frac23\frac{N}{\log^3N}.
\]
Therefore
\[
\boxed{
S\le
\left(\frac23+o(1)\right)
C_N\frac{N}{\log^3N}.
}
\]

The three main constants are therefore:

\[
\begin{array}{c|c}
\text{Quantity} & \text{constant}\\ \hline
T_\ell/[C_NH/\log^2H] & 16\\
T_\ell/[C_NV/\log^2V] & 1.6\\
S/[C_NUV/(\log U(\log V)^2)] & 0.16\\
S/[C_NN/\log^3N] & 2/3
\end{array}
\]

---

# 9. Dependence of \(C_N\) on an adversarial \(N\)

The singular factor is not uniformly bounded. For
\[
N=2\prod_{3\le p\le y}p,
\]
PNT and Mertens estimates give
\[
C_N\asymp \log y\asymp\log\log N.
\]
Thus retaining \(C_N\) is genuine moving-\(N\) dependence, not cosmetic.

A simple explicit upper bound is available. For \(p\ge3\),
\[
\frac{p-1}{p-2}\le\left(1-\frac1p\right)^{-2},
\]
because
\[
(p-1)^3\le p^2(p-2).
\]
Therefore
\[
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
\le
\left(\frac{N/\varphi(N)}2\right)^2.
\]
Using the classical explicit totient estimate
\[
\frac N{\varphi(N)}
<
e^\gamma\log\log N+\frac{2.50637}{\log\log N},
\]
one obtains, for \(\log\log N\ge2\),
\[
\frac N{\varphi(N)}\le2.5\log\log N.
\]
Hence
\[
C_N
\le
C_2\left(1.25\log\log N\right)^2
<
1.032(\log\log N)^2.
\]
This is more than sufficient for all uniformity claims. It also shows why replacing \(C_N\) by an absolute constant would be incorrect.

---

# 10. Comparison with the product-cardinality cap

Ignoring the condition that \(N-\ell r\) be prime gives
\[
S\le |P||R|.
\]
The fixed-ratio PNT gives
\[
|P||R|
=
\left(0.01+o(1)\right)
\frac{UV}{\log U\log V}.
\]
The ratio of the new upper bound to this cap is
\[
\frac{0.16\,C_NUV/(\log U\log^2V)}
{0.01\,UV/(\log U\log V)}
=
16(1+o(1))\frac{C_N}{\log V}.
\]
Using the explicit bound above,
\[
16\frac{C_N}{\log V}
\ll
\frac{(\log\log N)^2}{\log N}\longrightarrow0.
\]
Thus the new estimate improves the product-cardinality cap uniformly in \(N\), including adversarial primorial \(N\).

This is only an upper-bound improvement. No positive lower bound for the physical incidence sum has been proved.

---

# 11. Covering the bad ordered-pair range

Now consider the ordered range
\[
\frac N2\le\ell r\le N-3,\qquad
\ell\le r,\qquad
\ell^2>r.
\]
From \(\ell^2>r\) and \(\ell r\le N\),
\[
\ell^3>N,
\]
while \(\ell\le r\) and \(\ell r\le N\) imply
\[
\ell^2\le N.
\]
Thus
\[
N^{1/3}<\ell\le N^{1/2}.
\]

For fixed \(\ell\) in this range, relax both the diagonal and square restrictions and use
\[
\frac{N}{2\ell}\le r\le\frac N\ell.
\]
This is a conservative overcover: near \(\ell=\sqrt N\), it includes some \(r<\ell\); at the lower endpoint it includes the equality \(\ell^3=N\). The lower product endpoint \(N/2\) is retained exactly. Replacing \(N-3\) by \(N\) is also conservative.

## Ideal mesh-free integral

The fixed-\(\ell\) sieve bound contributes approximately
\[
16C_N\frac{N}{2\ell}\frac1{\log^2(N/\ell)}.
\]
Summing over primes \(\ell\) introduces \(d\ell/\log\ell\). Therefore the main covering cost is
\[
16C_N\int_{N^{1/3}}^{N^{1/2}}
\frac{N}{2\ell}
\frac{d\ell}{\log\ell\,\log^2(N/\ell)}.
\]
Write
\[
\alpha=\frac{\log\ell}{\log N}.
\]
Then
\[
d\ell=\ell\log N\,d\alpha,
\]
and
\[
\log(N/\ell)=(1-\alpha)\log N.
\]
Consequently the integral equals
\[
\frac{C_NN}{\log^2N}
\frac{16}{2}
\int_{1/3}^{1/2}
\frac{d\alpha}{\alpha(1-\alpha)^2}.
\]
The elementary partial fraction decomposition is
\[
\frac1{\alpha(1-\alpha)^2}
=
\frac1\alpha+\frac1{1-\alpha}+\frac1{(1-\alpha)^2}.
\]
Hence
\[
\int_{1/3}^{1/2}
\frac{d\alpha}{\alpha(1-\alpha)^2}
=
\frac12+\log2.
\]
The ideal covering constant is therefore
\[
\boxed{
8\left(\frac12+\log2\right)
=
4+8\log2
=
9.545177\ldots
}
\]
in units \(C_NN/\log^2N\).

This is already much larger than \(1.9728\), before charging any mesh overcover.

## A \(1.1\)-mesh

Let \(q=1.1\). Partition the \(\ell\)-range into multiplicative intervals
\[
(a,qa].
\]
For such a row, the union of the admissible \(r\)-ranges over all \(\ell\in(a,qa]\) lies in
\[
\left(\frac{N}{2qa},\frac Na\right],
\]
whose ratio is \(2q=2.2\). At most
\[
\left\lceil\frac{\log(2.2)}{\log(1.1)}\right\rceil=9
\]
column bins are needed. Thus there are
\[
\asymp\frac{\log(N^{1/6})}{\log1.1}
\]
row bins and at most nine compatible column bins per row.

With exact partial bins, the staircase overcover factor relative to the ideal row area is
\[
M(q)
=
\frac{(q-1)(2q-1)}{q\log q}.
\]
For \(q=1.1\),
\[
M(1.1)
=
\frac{0.1\cdot1.2}{1.1\log1.1}
=
1.14459\ldots.
\]
Therefore the \(1.1\)-mesh constant is
\[
(4+8\log2)M(1.1)
=
10.9253\ldots.
\]

If a final partial bin is too short for the fixed-ratio PNT input, merge it with its neighbor. The resulting interval ratio is at most \(q^2=1.21\). This gives the endpoint-safe factor
\[
M(q^2)
=
\frac{(q^2-1)(2q^2-1)}{q^2\log(q^2)}
=
1.2928\ldots,
\]
and hence the conservative constant
\[
(4+8\log2)M(1.21)
=
12.34\ldots.
\]

Thus the covering cost from this same Selberg upper is conservatively
\[
\boxed{
S_{\rm bad}
\le
(12.35+o(1))C_N\frac{N}{\log^2N},
}
\]
and the more optimistic exact-\(1.1\) version is
\[
S_{\rm bad}
\le
(10.93+o(1))C_N\frac{N}{\log^2N}.
\]

## Covering remainders

The remainder remains negligible. For a column interval of length comparable to \(r\), the explicit bound is
\[
\ll \frac{r}{\log^4 r}.
\]
For a fixed row, \(r\asymp N/\ell\). Summing even over all integers \(\ell\in[N^{1/3},N^{1/2}]\) gives
\[
\sum_\ell \frac{N/\ell}{\log^4N}
\ll \frac{N}{\log^3N}
=o\!\left(\frac{N}{\log^2N}\right).
\]
The number of column bins is uniformly bounded.

There are two endpoint corrections in the full bad range:

1. If \(N-\ell r\) is a prime at most \(R_0\), the sieve excludes it. For fixed \(\ell\), there are at most \(\pi(R_0)\le R_0\) such values. Their total contribution is at most
   \[
   \sum_{\ell\asymp N^{1/3}\text{--}N^{1/2}}R_0
   \ll N^{3/4}
   \]
   up to logarithmic factors, hence \(o(N/\log^2N)\).

2. A prime \(r\mid N\) is excluded from the physical \(R\)-set. If \(N-\ell r\) is also prime, then
   \[
   N-\ell r=r\left(\frac Nr-\ell\right)
   \]
   forces \(N/r-\ell=1\), so there is at most one such \(r\) for each \(\ell\). The total correction is \(O(\sqrt N)\), again negligible.

These corrections are absent from the original narrow rectangle because \(N-\ell r\asymp N\) and the divisor case was ruled out above.

---

# 12. Comparison with \(1.9728H_N\)

The supplied input does not define \(H_N\), so no unconditional identification can be made. The exact criterion for the \(1.1\)-mesh estimate to be competitive is
\[
H_N
\ge
\frac{10.9253}{1.9728}
C_N\frac{N}{\log^2N}
=
5.538\ldots\,C_N\frac{N}{\log^2N}.
\]

For the endpoint-safe constant \(12.34\), the required factor is about \(6.25\).

In particular:

- If \(H_N=C_NN/\log^2N\), then
  \[
  10.93>1.9728,
  \]
  so the covering constant fails.

- If \(H_N=N/\log^2N\), then \(C_N\ge C_2\), and even the ideal constant gives
  \[
  9.545C_N\ge 9.545C_2\approx6.30>1.9728.
  \]

Thus the constants fail even before charging the mesh overcover, endpoint corrections, or any mismatch between the lower support and the covered support.

No inference about \(G(1.5)\) follows. Such an inference would require:

- a valid upper over the full product range, not merely this bad ordered-pair sector;
- control of the near-\(N\) endpoint and all factor orderings;
- matching lower support;
- and a verified lower mass, not merely the supplied comparison number.

None of those is supplied or proved here.

---

# Self-audit

- **Local factor at \(2\):** checked; the two conditions coincide, giving \(\nu(2)=1\), not \(2\).
- **Odd divisors of \(N\):** checked; the two forbidden residues coincide.
- **The prime \(\ell\):** checked; only one residue is forbidden. It is nevertheless inactive because \(\ell>R_0\).
- **Other primes:** two distinct residues; no accidental collision.
- **Endpoint uniformity:** each residue class has discrepancy \(<1\), so \(|e_d|\le\nu(d)\).
- **\(P\) versus \(P^*\):** kept distinct. \(P\) is the physical factor interval; \(P^*\) is the sieve-prime set up to \(R_0\).
- **Selberg level:** \(d\le R_0\) in \(J\), but the remainder runs to \(R_0^2\), as required.
- **Dependent forms:** \(t\) and \(N-\ell t\) were treated jointly through their actual residue collisions.
- **Exceptional-factor monotonicity:** the exact ratio is monotone in \(B/A\) because \(h_0\ge h\).
- **Large exceptional primes:** they are inactive. Charging them through full \(C_N\) is an explicit upper loss, not an error term.
- **Adversarial primorial \(N\):** \(C_N\) can grow; no false absolute uniformity was used.
- **Physical exclusions:** prime divisors of \(N\) in \(R\) were checked separately.
- **Number of rectangles:** logarithmic row count and at most a fixed number of columns per row were explicitly integrated.
- **Square and diagonal:** both were relaxed in the covering integral, so the integral is conservative.
- **Lower bounds:** no physical prime-pair lower bound was assumed or proved.
- **GRH:** not used anywhere.
