# R71r · Two small prime multipliers in simultaneous logarithmic windows

**Scope.** Local paper deduction. The only nonclassical analytic estimate used below is the **printed** [Hughes v1, (2.1), (2.2), Theorem 36](https://arxiv.org/html/2612.15815v1#S10), with a multiplicative coefficient on the selected primes, an unrestricted bounded remaining coefficient and fixed shift. No changes to his proof, R57–R70 register estimates, RCI hypotheses, GRH or sign conjecture are used. The other inputs are ordinary Bombieri–Vinogradov, the prime number theorem / Mertens, Brun–Titchmarsh, and standard dimension-one fundamental and dimension-two upper sieve bounds. The row variable is an ordinary odd integer, **not** a prime. The arguments concern genuine prime factors and actual prime outputs.

## 1. Statement

Fix \(0<\rho<1/2\). For all sufficiently large **fixed** F (depending on \(\rho\)), take
\[
 L=\log Y,\quad \ell=\log L,\qquad
 \ell=o(\log D),\quad \log D\le L^\rho,\qquad
 \mu=\log\frac{\log D}{F\ell},\quad \tau=1/\mu,\quad H=\tau\log D .
\]
In particular \(\mu\to\infty\) at an arbitrarily slow rate. Let
\[
 \mathcal Q=\{Y<q\le Y e^H:q\ \mathrm{odd}\},\qquad
 \mathcal D=\{D<d\le D e^H:\Omega(d)=2,\ P^-(d)>L^F\}.
\]
Then \(\sum_{d\in\mathcal D}d^{-1}=1+O(\log\mu/\mu)\). Write
\[
 \Theta(n)=1_{n\ \mathrm{prime}}\log n,\qquad
 \mathfrak S_2=2\prod_{l>2,\ l\ {\rm prime}}(1-(l-1)^{-2}),
 \qquad G(q)=\prod_{l\mid q,\ l>2}\frac{l-1}{l-2}
\]
(the products here and below are over primes). For \(h=2,-2\) we obtain
\[
 \frac1H\sum_{q\in\mathcal Q}\frac1q
 \left|\sum_{d\in\mathcal D}\frac{\Theta(qd+h)}d-\mathfrak S_2G(q)\right|
 \ \ll_\rho\ \left(\frac{\log\mu}{\mu\log\log\mu}\right)^{1/2}.       \tag{1}
\]
Allow constants also to depend on F. For all but \(o(H)\) in reciprocal q-mass both signs therefore have the predicted reciprocal-weighted asymptotic, with possibly different d's. For those q there are \(\gg D/L\) distinct successful d's for each sign. This also gives an unweighted density statement on **most** dyadic q-blocks of the stated window by another application of Markov. Neither window is claimed to be a single dyad. This is a many-row replacement result, not a result at \(q=1\), and says nothing about the two signs occurring at one d.

## 2. A common pivot, and ordinary costs

In Hughes take \(c=2,\ \rho<\vartheta<1/2,\ 0<\kappa<\min(\vartheta,(1-2\vartheta)/3),\ A=30\). Fix the resulting \(K=K_0,\ B,C_\flat\), then \(B_0>B+5\) and \(F>2(B_0+C_\flat+10)\). Put \(w=L^{B_0}\), \(W(n)=\prod_{l\le w}(1-1/l)^{-1}1_{P^-(n)>w}\). One may use the strict cutoff convention of Hughes instead (choose w nonintegral). Set
\[
 R=D^{1/(8\mu^2)},\qquad \mathcal P=\{D<p\le De^H:p\ {\rm prime}\},\qquad V=\sum_{p\in\mathcal P}1/p=\log(1+\tau)+O(1/\log D).
\]
Partition \((L^F,R]\) into log bands \(e^{w_j}<r\le\min(e^{2w_j},R)\), \(w_j=2^jF\ell,\ j\ge0\), retaining only nonempty prime sets. Split the bands into **four** disjoint families \(j\bmod4\). Each family fits Hughes with start \(2^{j\bmod4}F\ell\), multiplying heights by 16, at every scale \(x=Y^{1+o(1)}\) below. A partial last band is implemented by a zero coefficient. For a single family let S be its union, \(V_i\) the reciprocal mass of one band, and \(\lambda=\sum_{r\in S}1/r\). We have \(V_i\ll1\), \(O(\mu)\) bands and
\[
 \lambda=\tfrac14(\mu-\log(8\mu^2))+O(1),\qquad
 \sum_{\rm families}\lambda=\mu-\log(8\mu^2)+O(1/\ell).
\]
For odd n of size \(Y^{1+o(1)}\) define the common pivot error
\[
 F_0(n)=V^{-1}\sum_{p\in\mathcal P}\frac{(\Theta-W)(pn+h)}p .
\]
It has size \(O(L)\). Uniformly in \(r\in S\) and for any interval \(\mathcal J\subset[Y e^{-2H},Y e^{3H}]\),
\[
 \sum_{q\in\mathcal J,\ q\ {\rm odd}}\frac{|F_0(qr)|^2}q\ll 1+H .       \tag{2}
\]
To see this, work on dyads in q, majorize partial dyads by full ones and treat the two nonnegative averages separately. The diagonal costs \(O(L^2/(D V))\) per dyad. For \(p\ne p'\) the two forms \(rpq+h,rp'q+h\) exclude two roots at every odd prime except primes dividing \(rpp'(p-p')\). At r both are nonzero, at p or \(p'\) there is only one root, and away from these primes a divisor of \(p-p'\) costs the local factor \((l-1)/(l-2)\). Thus the ordinary dimension-two upper sieve through \(Y^{.01}\) for the true primes or through w for the model bounds the normalized dyad by \(O(G(|p-p'|))\); the r,p,\(p'\) factors are bounded absolutely. For clarity the exclusions can be majorized by just omitting the exceptional primes, giving \(O(G(|p-p'|)^2)\), also sufficient. For either exponent \(j=1,2\), expand \(G(a)^j=\sum_{b\mid a}k_j(b)\) on odd squarefree b with \(k_j(l)=O(1/l)\). For \(b\le D^{1/3}\), Brun–Titchmarsh summed over dyads gives \(\sum_{p'\equiv p\bmod b}1/p'\ll V/\varphi(b)\) within \(\mathcal P\); the Euler sum converges. For larger b the divisor sum at any nonzero difference costs \(D^{-1/3+o(1)}\). This proves (2).

## 3. Random missing factor, with its band visible

For each family separately we claim
\[
 \frac1{H\lambda}\sum_{q\in\mathcal Q}\frac1q
 \sum_i\left|\sum_{r\in{\rm band}\ i}\frac{F_0(qr)}r\right|
 \ll\sqrt{\frac{\log\mu}{\mu\log\log\mu}}.                                \tag{3}
\]
There is no prediction of independent primality in the individual r-columns.

We may restrict q to those squarefree at the primes in S with \(m=1+\#\{r\in S:r\mid q\}\in[\lambda/2,2\lambda]\). The excluded reciprocal probability is \(O(1/\lambda)\) by the first two moments: the density for divisibility by odd \(d\le R^2\) in the odd rows is \(1/d+O(1/Y)\), by summing harmonic progressions (retain the exact total odd mass in this normalization). The square tail is \(O(L^{-F})\). By (2) and Cauchy the cost in (3) is \(O(\lambda^{-1/2})\).

Represent \(q=c\prod_{j\ne i}r_j\), where c is odd and S-free and the \(m-1\) other prime factors are labeled in every order. Insert the missing \(r_i\in S\). Since \(R^m\le e^H\) for typical m, enlarge c to \(Y e^{-H}<c\le Y e^H\), retaining only the S-free and odd conditions. Drop the distinctness restrictions on the other positions **after** taking the absolute value. At each fixed list of band indices \(\mathbf b=(b_1,\ldots,b_m)\) use independent reciprocal prime laws inside the respective bands. Put \(f(\mathbf r)=F_0(c\prod r_i)\), let \(P_J\) denote averaging in the slots J, and set
\[
 \omega(c,m,\mathbf b)=
 \frac{\prod_{i=1}^m V_{b_i}}{H\lambda (m-1)!\,c}.
\]
The left side on the restricted rows is at most
\[
 \sum\omega\,\frac1m\sum_{i=1}^m \mathbb E|P_{\{i\}}f|.                   \tag{4}
\]
Indeed the slot i has its band's reciprocal mass from the inner sum and the other slots contribute the \(1/q\) factor. All slot choices have equal sums by symmetry. Enlarging c costs only a constant on this logarithmic window. More precisely
\[
 \sum \omega\ll1,\qquad \sum\omega\|f\|_2^2\ll1.                          \tag{5}
\]
Fix the last r and regroup the others into \(q'=c\prod_{j<m}r_j\). Its exact S-part determines m and c even with multiplicities. The number of orders is at most \((m-1)!\). Thus \(q'\in[Y e^{-H},Ye^{2H}]\), so (2), or the same with 1, gives (5) after averaging the last r. This is why an extra factor m is not lost.

Discard lists with some band occurring more than \(T=\lceil 10\log\mu/\log\log\mu\rceil\) times. Conditional on c,m the normalized weights are iid band choices of probabilities \(V_i/\lambda\); a union bound is \(O(\mu)(O(1)/T)^T\le\mu^{-6}\). Cauchy and (5) bound the loss in (4) by \(O(\mu^{-3})\). On the remaining lists, the orthogonal product decomposition gives
\[
 \frac1m\sum_i\|P_{\{i\}}f\|_2^2\le
 \frac{(K-1)T}m\|f\|_2^2+
 \sum_{\substack{|J|=K\\ b_j\ (j\in J)\ {\rm all\ distinct}}}\|P_Jf\|_2^2.       \tag{6}
\]
In fact a tensor part missing j slots survives on the left with coefficient \(j/m\). If those slots do not include K distinct bands then \(j\le(K-1)T\); otherwise it is counted at least once on the right. Only **one** family enters (6) at a time.

## 4. Paying every K-slot error by the printed theorem

The sum against \(\omega\) of the last term of (6), allowing also the discarded lists, is \(O(L^{-10})\). Use \(\|P_J f\|_2^2\ll L\,\mathbb E|P_Jf|\). Fix the K selected band indices in a specified order. There are \(O_K(\mu^K)\) choices. By slot symmetry choose the first K positions and multiply by \(\binom mK\). Linearize each absolute value with a sign depending on c, the list and the remaining primes only. The selected prime masses \(V_i\) exactly cancel their averaging denominators. Collect
\[
 a=\prod_{i\le K}r_i,\qquad q_0=c\prod_{i>K}r_i,\qquad u=pq_0 .
\]
For each \(q_0\), its S-part fixes c and m. The order count is at most \((m-K)!\), and
\(\binom mK(m-K)!/(\lambda(m-1)!)=m/(\lambda K!)\ll_K1\).
After summing over \(p\mid u,\ p\in\mathcal P\), we therefore get, up to the outer factor \(1/(HV)\), a sum
\[
 \sum_{a,u}\frac{\xi(a)\gamma(u)}{au}(\Theta-W)(au+h),\qquad
 |\gamma|\ll_K L .                                                       \tag{7}
\]
Here \(\xi\) just selects the prescribed prime ranges from each of the K distinct bands; the shift of the prime is not in the coefficient. In particular the ambiguity in recovering p costs at most \(\log_2 u=O(L)\), not the number of candidate primes before the divisor condition. No multiplication of signs from other values of a occurs.

Replacing \(\Theta\) by \(\Lambda\) costs \(Y^{-1/2+o(1)}\) by the divisor bound on the number of products giving each proper prime power. All \(au+h\) lie between \(Y^{1-o(1)}\) and \(Y^{1+o(1)}\); partition into \(O(L)\) exact dyads \(x<n=au+h\le2x\), taking all contributions of (7) in each. Use a smooth compactly supported function of \(\log(au/x)\) equal to \(x/(au)\) on \([1/2,3]\) in the unlogged variable. Fourier inversion has bounded total absolute mass and contributes only unit twists \(a^{it},u^{it}\). In Hughes (2.2) take \(\mathfrak a=1,\nu=-h\) and the second estimate. The selected coefficient with the twist is multiplicative on the prime labels; \(\gamma\) divided by \(O_K(L)\) is a permitted arbitrary coefficient. Each dyad costs \(\ll L^{1-A}\) **after** the \(1/x\) factor. Our four starts and common w are admissible since \(\log x\sim L\) and the upper band exponents are \(O(L^\rho)\). We have \(1/(HV)\ll1\) eventually, \(\mu^K\le L^{o(1)}\). The initial L loss from the square is harmless. This proves the claimed bound. Now (5), (6) and Cauchy give (3).

## 5. Restoring the model and the actual multiplier window

Uniformly for \(q\in\mathcal Q\) and \(r\) in any family,
\[
 V^{-1}\sum_{p\in\mathcal P}\frac{W(prq+h)}p
 =\mathfrak S_2G(q)(1+O(\mu^{-1}))+O(\mu^{-1}).                            \tag{8}
\]
Indeed \(r>w\). For each odd prime \(l\le w\) not dividing q we exclude one **unit** class of p; primes dividing q and the prime 2 never obstruct. Apply the two signs of the ordinary linear sieve fundamental lemma with level \(D^{1/4}\) to the sequence of primes p with weights \(1/p\). The sieve dimension is one because the densities \(1/(l-1)\) on the retained odd primes have the standard Mertens upper product, uniformly on deleting any subset. The sieve parameter is \(\gg e^\mu\), so the relative error is \(O(1/\mu)\) or smaller. The CRT remainders summed at this level are \(\ll_J(\log D)^{-J}\) for every fixed J by ordinary maximal Bombieri–Vinogradov and partial summation over dyads in \(\mathcal P\) (there are \(O(\log D)\) dyads, absorbed by increasing J). This absorbs the factor \(\ll\log w/V\) since \(\log D=F\ell e^\mu\). The surviving density times the normalization of W is
\[
 2\prod_{2<l\le w}(1-(l-1)^{-2})
 \prod_{\substack{l\mid q\\2<l\le w}}(l-1)/(l-2).
\]
The tail is \(1+O(L/w)\) in relative size. This proves (8). In harmonic row averages \(G(q)\) is bounded, by expansion as in (2) or by summing harmonic multiples.

Summing (3) over the four families with weights \(V\lambda\), then applying (8), proves (1) for the rectangular pairs \(r\le R,\ p\in\mathcal P\), since \(V\sum\lambda=1+O(\log\mu/\mu)\). We detail the support change. For \(L^F<r\le R\), shifting p to \((D/r,De^H/r]\) loses or gains reciprocal mass \(O(\log r/\log D+1/\log D)\) per r by prime Mertens. Summed with \(1/r\) the error is \(O(\log R/\log D)=O(1/\mu^2)\). For the omitted smaller factor \(R<r\le\sqrt{De^H}\), the allowed larger prime \(p\ge r\) has reciprocal mass \(O(1/\mu)\) per r, again by Mertens since \(D/r\ge D^{(1-\tau)/2}\). The r-mass there is \(O(\log\mu)\). This proves the asserted unweighted reciprocal mass and bounds the symmetric difference. For the true prime weight, each fixed odd product d in this difference satisfies
\[
 H^{-1}\sum_{q\in\mathcal Q}\Theta(dq+h)/q\ll d/\varphi(d)\ll1
\]
by Brun–Titchmarsh on dyads, \(d=Y^{o(1)}\), \((d,h)=1\). Thus the same loss is valid in mean absolute row error. Every genuine two-factor multiplier is counted exactly once by the smaller-factor convention. This finishes (1). The counting lower bound there follows since each success contributes at most \((1+o(1))L/D\).

**What has not been removed.** The common independent pivot was essential for the bounded energy in (2); averaging one remaining label alone without that pivot is not justified here. The broad q-window, though logarithmically shrinking relative to \(\log D\), pays for the enlargement after removing the S-part. A single prescribed dyad would not pay it. Finally the main term is for \(qd\pm2\) prime with d a semiprime and q generally composite; it neither evaluates nor bounds the desired unweighted \(rs+2\) prime total with q absent.
