# Audit 54 — a cap from two selected prime factors

**Verdict.** Pass for the mathematical implication in [paired-prime-cap](../scout/paired-prime-cap.md), including all four numerical examples and the excess estimate in §4. The improved part uses K5 Proposition 7.1 directly. The fallback \(3.443\) on the rest of the simplex is the separate input [k5-window, (1)](../scout/k5-window.md). I checked the application here, taking that older estimate on its stated symmetric regions. The final section gives a slightly stronger uniformity statement and its limit.

## Evidence

The three input hashes agree with audit-54. I checked the Iwaniec scan GL-W0008 against SHA-256 `a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9`. For the [online scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2) the exact Theorem 1 is on printed p. 309, right half of **scan page 2**. The anchor in the note points one scan page later. The statement of [K5 Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) is on printed p. 18, local extraction lines 1633–1698. My prior [§7 review](audit-k5-section7.md) covers the upstream proof and the status of its external inputs. This audit is on paper. No Lean or publication action was taken.

## 1. Rectangles, multiplicity and the normalized measure

For the selected coordinate pair, use \(r<s\) and \(u=rs\). Sort the other three primes strictly within their own group and let \(v\) be their product. The original sorted distinct tuples in the box inject into the product of the two arrays. Each array is an indicator, including when two intervals coincide. Losing a comparison across groups can only add tuples with the compared primes in the same grid interval, because grid indices were weakly increasing before dropping comparisons. Losing a restriction on \(uv\) or on the shape of the tuple enlarges the region by a relative \(O(1/L)\) at the two radial endpoints and \(O(1/L)\) in the logarithmic coordinates. Consequently \(0.9x<N-uv<1.6x\) for large \(x\). In a fixed rectangle each integer \(uv\) has at most \(\binom52=10\) representations, by allocating two entries of its multiset of prime factors. Repeated prime values only reduce the number of distinct allocations. This per-rectangle count is the one used for the large common divisor tail.

For a precise count of all boxes, fix a finite partition of the sorted simplex first. Within each part an ordered tuple determines all its coordinate intervals. Extra multiplicity between parts can occur at a shrinking neighborhood of their boundaries, or where exchanged coordinates nearly coincide. Outside those strips there is one sorted representative. Products with a repeated prime have total count \(O(x\sum_{m>x^{.14}}m^{-2})\) up to the fixed multiplicity of the partition. For a fixed enlargement of a cell one can fix four primes and count the fifth by the prime number theorem in the radial interval. Its leading factor for product \(a\) of the four is \(x/(2a L t_5)\), with \(t_5=1-\log a/L\) to accuracy \(O(1/L)\). The other four prime harmonic measures give \(\prod_{i\le4}dt_i/t_i\). All coordinates remain bounded away from zero. Shrinking the fixed enlargement therefore pays \(o(\Pi)\) on every boundary strip for \(\Pi=x/(2L)\). By symmetry, sorting divides the full integral by \(120\), exactly as in the note. The count is unweighted here. The reflected prime upper estimate is applied to each entire rectangle before discarding strips in this count, avoiding a loss of \(\log x\).

## 2. Uniform K5 input

In a genuine retained box the product \(P\) of the two lower endpoints and the product \(M\) of the other three give \(P<u\le2P,\ M<v\le2M\) since \((1+1/L)^3<2\). Thus \(X=PM\asymp x\), \(N\ll X\), and \(p=\log P/\log X=p_{ij}+O(1/L)\). All prime factors are \(>x^{.14}\), which dominates K5's roughness cutoff.

The \((u,d)=1\) restriction and the reduced residue in the actual sum force \((s,dq)=1\), just as in its comparator. At fixed such \(s\), apply the prime interval Siegel–Walfisz estimate to the first interval intersected with \(r<s\), with class \(b\bar s\bmod q\). If its lower scale before intersection is \(H\), the error is
\[
 \ll_A H\tau(d)^{C_\flat}(\log(2H))^{-A}.
\]
The estimate is uniform in both endpoints. For example remove primes dividing \(d\) at cost \(O(\omega(d))\) in the two sums and use Siegel–Walfisz up to \((\log(2H))^{A+3}\). Above that range use \(H/q+1\) and \(H/\varphi(q)\) with \(q/\varphi(q)\ll\log\log(3q)\). Summing over at most \(2P/H\) choices of \(s\) proves (2) with fixed data, since \(\log H\gg\log P\) on the whole grid. There is no short-interval relative error assumption.

Set \(a_1=\log D_1/\log X=p-2\eta\), \(a_2=\log D_2/\log X=d-p+2\eta\), \(d=h(p)-20\eta\). On the given range both \(a_i\) are bounded below by a positive constant, and \(d\le153/256<.6\). The third dyad \(Q_3=1/2\) contains exactly \(q_3=1\). The first inequality of K5 follows from \(a_1\le p-\eta\). The next three exponents are bounded by
\[
\begin{aligned}
2p+a_2 &=p+d+2\eta &&\le 1-18\eta,\\
7/32+p+a_1+5a_2+O(1/L)
 &=7/32-3p+5d+8\eta+O(1/L) &&\le 2-92\eta+O(1/L),\\
2p+a_1+4a_2 &=-p+4d+6\eta &&\le 2-74\eta.
\end{aligned}
\]
The \(O(1/L)\) from \(N^{7/32}\) is absorbed at fixed \(\eta\). The three margins beat \(8\eta,15\eta,15\eta\) respectively. At fixed total exponent \(d\), increasing \(a_1\) with \(a_2=d-a_1\) lowers every nontrivial exponent. Thus even the limiting split \(a_1=p\) yields exactly the three restrictions defining \(h\) for this use with \(q_3=1\).

## 3. Iwaniec at the endpoint

The scan pp. 307–309 treats a finite sequence with main mass independent of the divisor, here \(C=\sum_{u,v}\alpha_u\beta_v>0\). Empty selections contribute zero separately. Take the sieve primes outside \(N\) and \(\omega(\ell^j)=\ell/(\ell-1)\) there, zero on excluded primes. The prime 2 is excluded. The dimension-one product in (1) of the scan is at most the ordinary inverse Mertens product times
\(\prod_{\ell\ge w,\ell>2}(1+1/(\ell(\ell-2)))=1+O(1/w)\).
For (2) the sum over \(j\ge2\) at a permitted prime is \(1/(\ell-1)^2\). Its tail is \(O(1/w)\), so both constants are absolute for all \(z>w\ge2\). For the main term,
\[
 (1-1/(\ell-1))=(1-1/\ell)(1-1/(\ell-1)^2)\quad(\ell>2).
\]
Removing 2 supplies the factor 2 of \(S(N)\), and each excluded odd prime contributes \((\ell-1)/(\ell-2)\). Missing tails in the two correction products cost \(O((1+L)/z)\) relatively. This gives the stated \(V(z)\) uniformly and \(S(N)\gg1\).

Theorem 1 takes any two real scales \(M_I,N_I>1\) with \(D=M_I N_I\), and its range is inclusive at \(z=D^{1/2}\). With \((M_I,N_I)=(D_1,D_2)\), choose fixed \(0<\rho<1/3\). In (7)–(9) the upper error in braces is
\[
 \ll \rho+\rho^{-8}\exp(K_I+L_I)(\log D)^{-1/3}.
\]
The coefficients are 1-bounded and there are fewer than \(\exp(8\rho^{-3})\) bilinear terms. The printed strict bounds \(m<M_I,n<N_I\) can be written as weak bounds in (4) by zero extension at integral endpoints. The last sentence of the theorem permits the **joint** condition \(mn\mid P_{\mathcal P}(z)\). This matters for the squarefree convention. The proof on p. 312 also explicitly covers \(s=2\) for the upper estimate. In this range \(sF(s)=2e^\gamma\), giving \(F(2)=e^\gamma\).

## 4. Remainders, loss budget and cap

For \(k\mid P_{\mathcal P}(z)\) the sign of the comparator change is
\[
 r(k)-\Delta(k)
 =-\frac1{\phi(k)}\sum_{(uv,k)>1}\alpha_u\beta_v.
\]
Take absolute values only on this change. The cost for a fixed \(uv\) is \(O(L^2\sum_{\ell\mid uv}1/(\ell-1))\) with the sum over primes, hence \(O(L^2x^{-.14})\). This uses \(\phi(ab)\ge\phi(a)\phi(b)\) and \(\sum_{n\le t}1/\phi(n)\ll\log(2t)\). The number of pairs is \(O(X)\).

After the replacement, insert \(\sum_{e\mid(m,n)}\mu(e)\) while retaining \(m,n\mid P_{\mathcal P}(z)\) separately. In individual terms \(mn\) may contain squares. K5 is stated for that case, with \((m,N)=(n,N)=1\) and without any requirement \((m,n)=1\). For each \(e\le L^{A+6}\), divisibility by \(e\) is a separate restriction on each array, so taking the saving exponent \(2A+10\) pays both the count of \(e\)'s and \(O(L^2)\) dyadic pairs. For \(e>T=L^{A+6}\), the representation count gives \(|\Delta(k)|\ll X/\phi(k)\) since \(k\le D<X^{.6}\). Writing \(m=em',n=en'\) bounds this part by
\[
 \ll XL^2\sum_{e>T}\frac1{\phi(e^2)}
 = XL^2\sum_{e>T}\frac1{e\phi(e)}
 \ll XL^2\frac{\log(2T)}T.
\]
The last bound follows by dyadic summation. This proves an arbitrary fixed logarithmic saving for the whole remainder at fixed \(\rho,\eta\).

Every prime \(N-uv\) in the enlarged box is above \(z\). Its log weight divided by \(S(N)\) is at most \((L+O(1))/S(N)\). Thus the leading coefficient on \(C\) is
\[
 \frac{L+O(1)}{S(N)} V(z)F(2)
 =\frac{2L}{d\log X}+o(1)=\frac2d+o(1).
\]
The other main-term errors contribute \(O(\rho)+o_{\rho,\eta}(1)\), uniformly in the box and subsets. The additive error per box is \(O_{A,\rho,\eta}(xL^{1-A})\). Summing \(O(L^{10})\) boxes is harmless with \(A>20\).

To select the minimum, partition the sorted simplex by the interval endpoints and by which linear branch of each \(h(p_{ij})\) is active, then compare these positive denominators and \(2/3.443\). These choices give a finite polyhedral partition up to ties. Extend the fallback part by all permutations to use the symmetric version of the old estimate. Refine by fixed meshes for integration, using an upper coefficient on each cell. Take the limsup in \(x\) before \(\rho,\eta\downarrow0\), and then refine the mesh. Boundary contributions vanish by §1, using closure for upper estimates. The baseline is active at both qualification endpoints, so the envelope is continuous there. This proves (1) and its nonnegative fixed step-function version.

## 5. Arithmetic and postselection

At \(103/256\) the increasing branch \(57/160+3p/5\) meets \(1-p\) at \(153/256\). To the left the increasing branch is at most \(1/2+p/4\), and to the right the decreasing branch is at most \(1/2+p/4\). Hence the minimum coefficient is \(512/153\). In the table below \(m\) is the exact lower bound \(\min(1-b,57/160+3a/5)\), and \(k\) is the proposed rounded cap.

| Interval | \(10^5m\) | \(10^3 k\) | \(10^8(mk-2)\) |
|---|---:|---:|---:|
| [.376,.418] | 58185 | 3438 | 40030 |
| [.390,.410] | 59000 | 3390 | 10000 |
| [.397,.405] | 59445 | 3365 | 32425 |
| [.400,.403] | 59625 | 3355 | 41875 |

Every rounding is safely upward for the coefficient. In the near-equal open set the pair sums are in \((.390,.410)\), so the proposed \(3.44\) density on that entire set contradicts the bound on any fixed subpolytope of positive measure.

The strongest displayed claim in the note also passes. Fix \(\eta,\rho\), put \(K=2/(h(p)-20\eta)+C_0\rho\) with a sufficiently large absolute \(C_0\), and use the uniform absorption of the little-oh term for large \(x\). For **every** subset \(T\) of the triple side the argument gives
\[
 \sum_{v\in T}\sum_{u}\alpha_u(a_{uv}-K)
 \ll_{A,\rho,\eta}xL^{-A}.
\]
The bound is uniform before choosing \(T\). Taking \(T\) to consist of the positive rows gives exactly §4, without summing errors for the individual rows.

A strengthening follows with the same proof. For each larger paired prime \(s\) allow an arbitrary subinterval \(I_s\) of its partner's grid interval truncated at \(r<s\), possibly empty. Even a union of at most \(L^J\) subintervals for fixed \(J\) works by taking the initial Siegel–Walfisz saving \(A+J+2\) to obtain (2) at exponent \(A\). The box scales stay unchanged. All constants are uniform in this choice. With \(V\) the original triple support one obtains
\[
 \sup_{(I_s)}\sum_{v\in V}
 \left(\sum_s\sum_{\substack{r\in I_s\\r\ {\rm prime}}}
       (a_{rsv}-K)\right)_+
 \ll_{A,\rho,\eta,J} xL^{-A}.
\]
Equivalently, for any common subset \(T\subset V\), one may optimize the interval contribution over \(I_s\) separately at each \(s\) and add those maxima. The permitted tests are Cartesian between the selected paired products and \(T\). Intervals depending on individual \(v\)'s inside that sum would destroy this structure. Neither an upper bound for each row with a negligible relative error nor a signed estimate on the nonsifted region follows.
