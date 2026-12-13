# A one-sided parity test using two Mellin transforms

12 December 2026. C1, paper candidate, version 1. The final signed estimate (G) is **open**. The argument below derives a sufficient input. It does not assume any pair-correlation law, spectral zero-free width, Hardy–Littlewood formula or ratios conjecture. For zero ordinates it uses the project's Dirichlet GRH input for primitive inducing characters. This is a separate test from the odd-family compact-window statistic in [Liu, Prop. 2.3](https://hexagonmath.org/pdf/2612.01049v1#page=11).

## 1. Input which would suffice

Let $N$ tend to infinity through even integers, $L=\log N$, $\ell=\log L$. The weights $W,V$ below are fixed independently of $N$. Write $U^*(s)=\int_0^\infty U(x)x^{s-1}dx$ and
$$
 Z_U(\chi,T)=\sum_{\rho=1/2+i\gamma,\ |\gamma|\le T}U^*(\rho)N^{i\gamma}
$$
for nontrivial zeros of the primitive character inducing $\chi$, counted with multiplicity, **including** all central zeros. For $d>1$ let the star indicate primitive characters modulo $d$. Put
$$
 Q_N(T,R)=\frac{2}{N}
 \sum_{\substack{d\mid N,\ d>1\\N/d\le R}}
 \ \sum_{\chi\bmod d}^{*}\chi(-1)\Re\big(Z_V(\chi,T)\overline{Z_W(\chi,T)}\big).
$$
Take $T=\log(8\ell)$ and $R=\exp(10\ell^2/\log\ell)$ for sufficiently large $N$. It suffices to prove
$$
 \tag{G} Q_N(T,R)\ \ge -1+L^{-2}
$$
for every sufficiently large even $N$. With this input the number of ordered prime representations is $\gg N^2/(\varphi(N)L^4)$. A fixed gap above $-1$ would give the same bound with $L^2$ instead. The cutoff depends on $N$. A fixed height and a statement averaged over $N$ would not follow from this reduction.

There is also a power-scale option. Take $T=\log L,\ R=\sqrt N$. Then the sufficient hypothesis is $Q_N(T,R)\ge -1+N^{-0.49}$, giving $\gg N^{0.51}/L^2$ ordered pairs. Both versions concern a signed average over both parities of characters, with no separate estimate of a main term of size $\log N$.

## 2. Two fixed weights with doubly exponential vertical decay

Put $h(t)=\exp(-\cosh(2t))$, $g(y)=(2\pi)^{-1}\int_\mathbb R h(t)e^{-ity}dt$ and $M(z)=\int_\mathbb R e^{zy}g(y)^2dy$. The real even $g$ satisfies $|g(y)|\ll_b e^{-b|y|}$ for each $b<\pi/4$ by translating the line of integration towards $-\operatorname{sgn}(y)ib$. Indeed $|h(t+ib)|=\exp(-\cosh(2t)\cos(2b))$. Thus $M$ is analytic on $|\Re z|<\pi/2$. For real $|\sigma|<\pi/2$, Fourier inversion on the translated line and the product formula give
$$
 M(\sigma+it)=\frac1{2\pi}\int_{\mathbb R}
 h(v-i\sigma/2)h(t-v-i\sigma/2)\,dv.
$$
The integrand has modulus $\exp(-2\cos\sigma\cosh t\,\cosh(2v-t))$. Using $\cosh u\ge 1+u^2/2$ yields, locally uniformly in $\sigma$,
$$
 |M(\sigma+it)|\ll_\sigma \exp(-\cos\sigma\,e^{|t|}).
$$
The two real constants $M(1/2),M(3/2)$ are finite and positive. Set $a=M(1/2)/(2M(3/2))$ and
$$
 W(x)=\frac{(x/a)^{-1/2}g(\log(x/a))^2}{a M(1/2)},\qquad
 V(x)=(1-x)W(x).
$$
Then $W\ge0$ and $W^*(s)=a^{s-1}M(s-1/2)/M(1/2)$, $V^*(s)=W^*(s)-W^*(s+1)$. In particular $W^*(1)=1,\ V^*(1)=1/2$. For both weights, at $s=1/2+it$ the bound is $O(\exp(-c e^{|t|}))$ with $c=\cos(1)>0.54$. Throughout $-1/4\le\Re s\le1.02$ there is such a bound with a possibly smaller fixed positive $c$. Both weights are bounded and $O(x^{1.02})$ at zero and $O(x^{-1.02})$ at infinity (take $b=0.77$ in the bound for $g$). Hence all arithmetic sums used below converge absolutely.

## 3. Sign of the unwanted multiples

For characters **modulo $N$**, let $A_U(\chi)=N^{-1/2}\sum_{n\ge1}\Lambda(n)\chi(n)U(n/N)$. Define
$$
 B_N=\frac2N\sum_{\chi\bmod N}\chi(-1)\Re(A_V(\chi)\overline{A_W(\chi)}).
$$
Orthogonality and interchanging the two variables give the exact equality
$$
 B_N=\frac{\varphi(N)}{N^2}\sum_{\substack{m,n\ge1,\ N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n)W(m/N)W(n/N)\big(2-(m+n)/N\big).
$$
At $m+n=N$ the coefficient is 1. At $2N$ it is zero, and for every higher multiple it is negative. The principal character contributes a positive main term. This uses only two separable products in place of the exact all-multiple selector of [Gou–Wang–Xu, §3.5](https://arxiv.org/html/2611.18825v1#S3.SS5). It gives a lower test, not a way to recover a full asymptotic.

Write $r_2(N)$ for the number of ordered prime pairs. Boundedness of $W$ and the elementary bound $O(\sqrt N L)$ on proper prime powers below $N$ give
$$
 \tag{1} B_N\le \|W\|_\infty^2\,\frac{\varphi(N)L^2}{N^2} r_2(N)
          + O(N^{-1/2}L^3).
$$
Deleting nonunits only discards nonnegative terms on the target line. Nothing requires $V$ to be nonnegative. This sign check would fail if the positive and negative parity families were replaced by the odd family alone.

## 4. Uniform explicit formula and truncation

For a nonprincipal character modulo $N$ of inducing conductor $d$,
$$
 A_U(\chi)=-Z_U(\chi,\infty)+O(N^{-1/2}L).
$$
Here and below the constants depend only on the fixed weights. Indeed replacing $\chi$ by its primitive inducer costs at most
$N^{-1/2}\sum_{p\mid N}\log p\,\sum_{j\ge1}|U(p^j/N)|\ll N^{-1/2}L$,
by summing two geometric series on the two sides of $p^j=N$. For the primitive sum, Mellin inversion applied to $-L'/L(s,\chi^*)\,U^*(s)N^{s-1/2}$ on $\Re s=1.02$ allows a shift to $-1/4$. The pole at zero for a nonprincipal even character contributes $O(N^{-1/2})$, and all nontrivial zeros contribute with minus sign. The functional equation and the absolutely convergent logarithmic derivative at $5/4-it$ give $O(N^{-3/4}\log(2d))$ on the new line. For the horizontal sides take heights avoiding zeros by $\gg1/\log(2d(2+|t|))$ in successive unit strips. The classical unit-interval zero count and local partial fraction expansion give a logarithm-squared bound on these sides, dominated by the Mellin decay. These contour arguments use the standard Dirichlet $L$-function explicit formula ingredients, not a uniform approximation of pair correlations.

For the principal character the same calculation with zeta gives $A_U(\chi_0)=\sqrt N\,U^*(1)+O(1+N^{-1/2}L)$ using RH for the zeta zeros. Its contribution to $B_N$ is $1+O(N^{-1/2})$. The unit-interval zero bound $\#\{j\le|\gamma|<j+1\}\ll\log(2d(j+2))$ gives
$$
 |Z_U(\chi,\infty)|+|Z_U(\chi,T)|\ll L,\qquad
 |Z_U(\chi,\infty)-Z_U(\chi,T)|\ll (L+\log(T+2))\exp(-c e^T)
$$
for $T\ge1$ by grouping ordinates into intervals starting at $T+j$. Thus for $1\le T\le L$,
$$
 \tag{2}
 B_N=1+Q_N(T,R)
 +O\left(N^{-1/2}L^2+L^2\exp(-c e^T)
   +L^2\sum_{\substack{r\mid N\\r>R}}\frac1r\right).
$$
Every primitive character of conductor $d\mid N$ induces exactly one character modulo $N$. There are at most $\varphi(d)\le d$ of conductor $d$ and the last sum follows with $r=N/d$. All bounds cover imprimitive characters and both parities.

## 5. Cost of excluding small conductors

For the logarithmic version take $\sigma=\log\ell/(2\ell)$, so $L^\sigma=\sqrt\ell$. Rankin's trick gives
$$
 \sum_{r\mid N,\ r>R}\frac1r
 \le R^{-\sigma}\prod_{p\mid N}(1-p^{-1+\sigma})^{-1}.
$$
The log of the product is $O(\sqrt\ell\log\ell)=o(\ell)$, since primes up to $L$ contribute $O(\sqrt\ell\sum_{p\le L}1/p)$ by Mertens, and at most $L/\log L$ larger primes divide $N$. The bound is $L^{-5+o(1)}$. The second error term of (2) is $O(L^{2-8\cos(1)})=o(L^{-2})$. Hence (2) has total error $o(L^{-2})$. For the power version the divisor sum is at most $\tau(N)/\sqrt N=N^{-1/2+o(1)}$ and the height error is $O(L^2 N^{-\cos(1)})$. Both are $o(N^{-0.49})$. Combining each version with (1) proves the stated sufficient conditions.

## 6. What remains to be shown

No sign or cancellation across the two parity families has been proved at the precision of (G). Pointwise zero counts alone give a bound of order $L^2$, much too large. A missing representation would force the displayed signed average to be at most $-1+o(L^{-2})$ for the first parameters. The converse fails as a deduction from (1), since negative contributions from multiples $k\ge3$ remain. A next audit should test how much genuine arithmetic slack survives in this filter, before investing in the spectral bound. No priority claim is made.
