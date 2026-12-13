Let  
\[
\mathcal B=\{p:D_{1,1.4}(N)\text{ counts }p\},\qquad
\mathcal T=\{p:D_{1,1+b}(N)\text{ counts }p\}.
\]
Since \(1.4-1=2/5\), every \(p\in\mathcal B\setminus\mathcal T\) has at least one witness
\[
N=p+rq,\qquad q\ \text{prime},\qquad q^b<r\le q^{2/5},
\]
where \(r\) is prime. Choose one such witness for each lost \(p\). Thus distinct \(p\)'s are charged only once; multiple representations of one \(p\) can only enlarge the row bounds below.

### Edge cases

- \(r=1\) is never lost, since \(1\le q^b\) for every prime \(q\).
- \(q=2\) is impossible in a lost row because \(2^{2/5}<2\), while every prime \(r\ge2\).
- \(r=2\) is impossible. Indeed, \(2\le q^{2/5}\) implies \(q^2\ge32\), hence a prime \(q\ge7\). But
  \[
  b=\frac{3939}{10000}>\frac38,\qquad 7^{3/8}>2
  \]
  because \(7^3=343>256=2^8\). Hence \(q^b\ge7^b>2\), contradicting \(q^b<r=2\).
- \(r=q\) is impossible because \(q^{2/5}<q\) for \(q>1\).

Thus every lost row has distinct odd primes \(r,q\), and consequently \(p=N-rq\) is odd. In particular, no lost row has \(p=2\).

### Small products and the \(r\)-band

Put
\[
X=N^{1-\delta}.
\]
For a chosen lost row with \(rq\le X\), set \(m=rq=N-p\). Unique factorization gives at most two ordered prime factorizations of \(m\), one if \(r=q\) and two otherwise. Different \(p\)'s give different \(m\)'s. Therefore the number of such lost \(p\)'s is at most
\[
2X=2N^{1-\delta}.
\]

Now suppose \(rq>X=N^{1-\delta}\). Since \(r>q^b\),
\[
q<r^{1/b},\qquad rq<r^{1+1/b},
\]
and hence
\[
r>N^{(1-\delta)b/(1+b)}=N^\alpha.
\]
Also \(r\le q^{2/5}\) gives \(q\ge r^{5/2}\), so
\[
rq\ge r^{7/2}.
\]
Since \(rq=N-p<N\), this gives
\[
r<N^{2/7}=N^\beta.
\]
Thus every remaining nondivisor row lies in
\[
N^\alpha<r\le N^\beta.
\]

If \(r\mid N\), then \(r\mid N-rq=p\). Since \(p,r\) are prime, necessarily \(p=r\), and then
\[
q=\frac Nr-1.
\]
Thus there is at most one such row for each prime divisor \(r\mid N\), and the number of these rows is at most
\[
\tau(N)\le 2\sqrt N.
\]
The left side of U excludes precisely these \(r\mid N\) rows. Its right side may include them, which is harmless because it will be bounded over all primes. Moreover, eventually \(N^\alpha>2\), so \(r=2\) never occurs in U and its displayed factor is nonsingular.

Consequently, if \(R_N\) denotes the U-bound for the nondivisor rows,
\[
|\mathcal B\setminus\mathcal T|
\le R_N+2N^{1-\delta}+2\sqrt N. \tag{1}
\]

Since every factor in the finite product defining \(C_N\) is \(>1\),
\[
C_N\ge C_2>0,
\]
and therefore
\[
N^{1-\delta}=o(H_N),\qquad \sqrt N=o(H_N). \tag{2}
\]

### Consumption of U

For \(r>N^\alpha\),
\[
\frac{r-1}{r-2}=1+\frac1{r-2}=1+O(N^{-\alpha})
\]
uniformly. Also, for \(r\le N^\beta\),
\[
\theta-\frac{\log r}{\log N}\ge\theta-\beta.
\]
Prime Mertens therefore gives, even if divisor primes are retained on the right,
\[
\sum_{N^\alpha<r\le N^\beta}
\frac{r-1}{r(r-2)(\theta-\log r/\log N)}
\le
\frac{\log(\beta/\alpha)+o(1)}{\theta-\beta}. \tag{3}
\]

Set
\[
u=\frac{\beta}{\alpha}-1.
\]
For \(u\ge0\),
\[
\log(1+u)\le u-\frac{u^2}{2}+\frac{u^3}{3},
\]
obtained by integrating \(1/(1+t)\le1-t+t^2\).

The exact parameters are
\[
\alpha=\frac{393896061}{1393900000},
\qquad
u=\frac{30527573}{2757272427},
\qquad
\theta-\beta=\frac{4993}{7000}.
\]
Writing \(n=30527573\) and \(d=2757272427\),
\[
6d^2-3nd+2n^2
=45364652779704973619,
\]
so
\[
u-\frac{u^2}{2}+\frac{u^3}{3}
=\frac{n(6d^2-3nd+2n^2)}{6d^3}.
\]
Hence the requested margin is
\[
\begin{aligned}
M
&=\frac{31}{500}
-\frac{28000}{4993}
 \left(u-\frac{u^2}{2}+\frac{u^3}{3}\right)\\
&=
\frac{5673724635575998142012272466081}
{22427116935285040302566273539775500}\\
&\approx 0.00025297315407>0.
\end{aligned}
\]
The linear replacement \(\log(1+u)\le u\) would not certify positivity: its corresponding cost is approximately \(0.0620882>31/500\).

Choose the fixed rational
\[
\varepsilon=\frac{M}{100}.
\]
Since \(u<1\) and \(\theta-\beta>1/2\),
\[
\frac{\varepsilon}{\theta-\beta}\log(1+u)
\le \frac{\varepsilon u}{\theta-\beta}
<\frac{M}{50}<\frac M4. \tag{4}
\]
Equations (3)–(4) and U give
\[
R_N\le
\left(
\frac4{\theta-\beta}
\left(u-\frac{u^2}{2}+\frac{u^3}{3}\right)
+\frac M4+o(1)
\right)H_N.
\]
By the definition of \(M\),
\[
R_N\le
\left(\frac{31}{500}-M+\frac M4+o(1)\right)H_N. \tag{5}
\]

Now choose \(N\) sufficiently large that the \(o(1)H_N\) term in (5), the U \(o_\varepsilon(H_N)\) term, and the two exceptional terms in (1) have total at most \(M H_N/4\). This is possible by (2). Then
\[
|\mathcal B\setminus\mathcal T|
\le
\left(\frac{31}{500}-\frac M2\right)H_N.
\]
Using L,
\[
D_{1,1+b}(N)
>
\frac{31}{500}H_N-
\left(\frac{31}{500}-\frac M2\right)H_N
=\frac M2H_N.
\]
Thus the requested explicit constant is
\[
\boxed{
c=\frac M2
=
\frac{5673724635575998142012272466081}
{44854233870570080605132547079551000}
}
\]
which is approximately \(0.000126486577\).

## Card

**Verdict: PASS — conditional implication only.**

**Exact assumptions used:**  
1. Input L exactly as stated.  
2. Input U exactly as stated, with the fixed rational \(\alpha,\beta,\theta\) above and fixed \(\varepsilon=M/100\). U is not proved or inferred here; its separately proposed source is the additional fixed-endpoint \(\pi\)-EH level \(0.999\) hypothesis.  
3. The stated prime Mertens estimate and elementary inequalities.

**Self-audit:**

- All parameters and \(\varepsilon\) are fixed before \(N\); all thresholds for L, U, Mertens, \(N^\alpha>2\), and error terms can be intersected.
- Only sufficiently large even \(N\) are used.
- \(r=1\) is retained; \(q=2\), \(r=2\), and \(r=q\) cannot be lost; lost rows have \(r,q,p\) odd.
- Rows with \(r\mid N\) have \(p=r\) and are bounded separately.
- Counting is of distinct \(p\)'s via one chosen witness per \(p\); ordered prime factorization multiplicity is at most two, and U counts rows rather than being assumed one-to-one with \(p\)'s.
- The fixed \(\varepsilon\)-cost is below \(M/4\), and all remaining \(o(H_N)\) and exceptional terms are collectively chosen below \(M/4\).
- No proof of U, no inference from L alone or GRH, and no unconditional Goldbach claim is made.
