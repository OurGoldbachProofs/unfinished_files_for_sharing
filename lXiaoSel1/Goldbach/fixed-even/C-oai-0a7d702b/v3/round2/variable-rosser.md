# Centering one short Rosser polynomial on both distributions

12 December 2026. Batch 39, taking over the unscheduled second calculation of batch 38. This paper lemma does not use K5. It makes no assertion on a genuine prime distribution error. It uses [Iwaniec, Lemma 3, (12), printed p. 313](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=4), in the same convention as [the common upper weights](two-weights.md) and their [independent review](audit-two-weights.md).

## 1. The weights

Let $N=2x$ be sufficiently large and even. Set $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $S=S(N)$ the binary singular series and $y=\exp(L^{1/10})$. Take $E=.027$ and $R=.065$. Put $z=x^{E/2}$, $D=x^E$, $U=\{p<z:p\text{ prime},p\nmid N\}$. Apply the explicit upper Rosser rule with support on squarefree products from $U$ below $D$. Denote its coefficients by $\lambda_e$ and its divisor sum by $\Lambda(m)$. This is not the von Mangoldt function. We have $|\lambda_e|\le1$ and $\Lambda(m)\ge0$ for all positive $m$, with equality to one when no prime of $U$ divides $m$. Write
\[
 Z=\sum_e\lambda_e/\varphi(e),\quad V_N=\prod_{p\in U}(1-1/(p-1)).
\]
The argument in §§1–2 of the common-weight paper uses the full dimension-one condition for arbitrary subsets of $U$, independently of $s=\log D/\log z$. Here $s=2$, so $F(s)=e^\gamma$ exactly. Hence, uniformly for even targets,
\[
   V_N\le Z\le(e^\gamma+o(1))V_N=(2/E+o(1))S/L.
\]
The last identity is Mertens with the singular-series factors as in [the cofactor note §2](rough-model-floor.md).

Use the square coefficients $\rho_f$ of §§4–6 of the common-weight paper for this $U$, now of radius $x^R>z$. They are supported on $f<x^{2R}$ with primes below $x^R$, with $|\rho_f|\le3^{\omega(f)}$. The divisor sum $B(k)$ is nonnegative and equals one if $P^-(k)\ge x^R$. Conditioning first on the marks in the square and applying the same deleted-subset estimate, the local factor $C_U$ cancels against the leading constant of the normalizing sum $G=C_U R L+O(1)$. Thus
\[
 0\le \sum_{(e,f)=1}\lambda_e\rho_f/(ef)\le
                   (2/E+o(1))\,S/(R L^2).                       \tag{1}
\]
There is no need for $F(2)$ to be near one. We center the same polynomial in all data.

## 2. Exact baseline to the needed precision

Use $b_n=C_y1_{(N-n,\prod_{p<y}p)=1}/S$, $C_y=\prod_{p<y}(1-1/p)^{-1}$. For any subfamily $\mathcal Q$ of the triple region (1) of [the asymmetric layer](asym-four.md) put $T=\sum_{q\in\mathcal Q}1/q$ and
\[
 \mathscr L_{\mathcal Q}(f)=\sum_{q\in\mathcal Q}\sum_{qm\in I}
                             \Lambda(m) f_{qm}.
\]
The baseline satisfies, uniformly over these subfamilies,
\[
   S\mathscr L_{\mathcal Q}(b)=(x/2)T Z+O_A(xL^{-A})\qquad(A>0).    \tag{2}
\]

To see this, expand $\Lambda$. For fixed $q,e$, write $n=qej$. The factors of $q$ exceed $y$ and $qe$ is a unit modulo $N$ in the sense $(qe,N)=1$. At each prime $p<y$ dividing $e$ the model condition is automatic. At every other prime below $y$ exclude exactly one class of $j$ modulo $p$. Bonferroni brackets of consecutive orders $2\lceil(\log L)^2\rceil-1$ and $2\lceil(\log L)^2\rceil$ have total support through $x^{o(1)}$. Each class count costs $O(1)$ at the endpoints, since all primes in the product are distinct. The difference of the density brackets is bounded by $(\sum_{p<y}1/p)^k/k!$ for the even order $k$, saving any power of $L$. The total endpoint cost including $C_y$ is $\ll x^{.547+o(1)}$. The normalized product density in $j$ is precisely
\[
                \prod_{p\mid e,\ p<y}(1-1/p)^{-1}.
\]
Replacing it by $e/\varphi(e)$ costs a relative $O(L/y)$ even pointwise, as there are $O(L)$ possible prime factors. All the errors can be summed absolutely by $\sum_{e<D}1/\varphi(e)\ll L^2$ and $T=O(1)$. This proves (2).

## 3. The changed data

On the multiple of a selected $q$ no prime in $I$ is present. An erased three-factor index would need to equal $q\le x^{.52}<x/2$, which is impossible. A compensator has a prime above $x^{.500001}$, so the much smaller individual labels of $q$ must divide the rest. Their product exceeds its permitted size. Hence in the [variable-cap family](variable-cap-wall.md) all changes $w^*_n=a^*_n-b_n$ on these multiples are nonnegative quintuple increments. Their cofactors have no prime below $x^{.14868}$. It follows identically that
\[
 \mathscr L_{\mathcal Q}(w^*)=\sum_{q\in\mathcal Q}\sum_{qm\in I} w^*_{qm}.
\]
This property is special to these changes. On genuine data small factors remain in the weighted count. They must not be removed when using (1) or (2).
