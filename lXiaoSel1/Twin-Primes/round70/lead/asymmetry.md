# R70 · A sharp asymmetry of the fluctuations

**Scope.** Paper deduction taking [R68 (3)](../../round68/lead/extremal.md) as input, hence dependent on the project modifications to Hughes, not a printed theorem or a verified priority claim. The moment estimates beyond the first require an additional argument on the true primes; raising the power in an averaged absolute bound is not valid.

## 1. Two scales for all fixed moments

Take the notation and strict parameter conditions of [R68 §§1–2](../../round68/lead/extremal.md): \(Y<q\le2Y,\ L=\log Y,\ \ell=\log L,\ \lambda=\log\ell,\ W=\prod_{p\le c\ell}p\). The product d is uniform on \(\mathcal D\), products of k distinct primes from \((U,1.1^{1/k}U]\), \(U=\exp(L^{1/4000})\). We take \(k=6,8,10\) with \(b+c<.398,1.398,2.378\) respectively. Let S be any subset of the q interval with \(|S|\ge Y/L^b\), or a subset of the primes with the same size constraint. Write A for b or \(b-1\) respectively and require \(A>0,\ c>0\). Define
\[
 C=\log(1+A/c),\qquad
 F=\frac{L\varphi(W)}{W|S|}\#\{q\in S : Wdq+h\text{ prime}\},
       \qquad h=1\text{ or }-1 .
\]
For every **fixed real** \(p\ge1\), with \(x_+=\max(x,0)\),
\[
 \boxed{\displaystyle
  \sup_S\mathbb E_d(1-F)_+^p\sim C/\lambda,\qquad
  \sup_S\mathbb E_d(F-1)_+^p\sim (C/\lambda)^p.}                     \tag{1}
\]
The same sequence of S attains both bounds for all fixed p. Thus the supremum of the absolute p-th moment about 1 is asymptotic to \(2C/\lambda\) if \(p=1\) and \(C/\lambda\) if \(p>1\). The supremum probability of complete failure already attains the same order and constant as the worst second moment. This does not characterize every near-extremizer. The positive excess is instead typically small even for the worst sets. These are moments over d for a chosen set S, not over individual q.

## 2. Removing both the prime and sieve tails

Let M be the full normalized model of R68 §2 and \(\widetilde M\) its truncation to \(c\ell<l\le V=\ell\lambda^D\), where l is prime and D can be any sufficiently large fixed constant. We show for fixed \(p\ge1\), choosing D depending on p, that
\[
        \|F-M\|_p+\|M-\widetilde M\|_p=o(\lambda^{-2})                \tag{2}
\]
uniformly in S. All norms are probability norms over d.

**True tail.** For every fixed \(\xi>0,B>0\),
\[
                  \Pr(F>L^\xi)\ll_{\xi,B} L^{-B}.                     \tag{3}
\]
In fact this step requires no register argument. Otherwise take the set \(\mathcal A\) where \(F>L^\xi\) with relative size at least \(L^{-B}\). For each q put \(J(q)=\mathbb E_{d\in\mathcal A}1_{\mathbb P}(Wdq+h)\). For each fixed positive integer r,
\[
               Y^{-1}\sum_{Y<q\le2Y}J(q)^r\ll_r \ell^{O_r(1)}L^{-r}.
\]
Expand over independent d in \(\mathcal A\). Repetitions cost \(O_r(1/|\mathcal A|)\), negligible as \(\#\mathcal D=L^{\omega(1)}\). Distinct slopes give r distinct roots away from primes dividing
\(W\prod_i d_i\prod_{i<j}(d_i-d_j)\) or at most \(2r\). The first product is nonzero of log size \(O_r(L)\). Dropping all such primes costs at most \(\ell^{O_r(1)}\), by Mertens up to \(L^2\) and a direct count above. The fixed-dimensional upper sieve on the full integer interval, say to \(Y^{1/(1000r)}\) at level \(Y^{1/4}\), gives the bound: remainders on squarefree moduli v are \(O(r^{\omega(v)})\), and all output primes exceed the sifting limit. Equivalently, use Selberg's sum over products up to \(Y^{1/10}\); under the product weights the mean log size is at most \((1/1000+o(1))\log Y\), keeping a fixed fraction of the normalizer.

By Hölder on S, \(\mathbb E_{\mathcal A} F\ll_r \ell^{O_r(1)} L^{b/r}\). Taking \(r>b/\xi\) is a contradiction for all sufficiently large Y. Since \(F\le L,\ M\ll\ell\), equation (3) and R68 (3) imply a fixed power saving in L for \(\|F-M\|_p\): take B larger than \(p+2\) and \(\xi>0\) with \(p\xi<\nu/2\), where \(\nu\) is the saving in R68 (3).

**Sieve tail.** Uniformly for every fixed positive integer r, \(\mathbb E M^r=O_r(1)\). To see this, average r independent q from S, paying \(O_r(\ell^r/|S|)\) for repeats. For distinct q the R68 §3 argument replaces d by independent uniform units at every sieving prime, for this one r-fold product moment. Indeed the only changes are at most r holes instead of two, weights \(r^j\) at order \(j\asymp\ell\), and a normalization \(O(\ell^r)\), all paid by the same fixed-power Bombieri–Vinogradov choice. The product is bounded above by
\[
 \exp\left\{O_r\left(1+
    \sum_i D_z(q_i)+\sum_{i<j}D_z(q_i-q_j)\right)\right\},\qquad
 D_z(v)=\sum_{l>z,\ l\mid v}1/l,\quad z=c\ell.
\]
This is because all nonexceptional l contribute \(1+O_r(l^{-2})\). The estimate in the proof of R68 (5), with \(T=c\ell\), bounds the exponential moments of each term with any fixed coefficient; conditioning on distinct q preserves the required atom bound up to a fixed factor. Apply Hölder. Now R69 [§2](../../round69/lead/loss-list.md) gives \(\|M-\widetilde M\|_2^2\ll\lambda^{-D-1}\). Since \(\widetilde M\le1+O_{D,c}(\log\lambda/\lambda)\), interpolation against any fixed integer norm exceeding p gives (2) once D is large enough.

## 3. Counting the mass, not just one heavy class

All primes below run over \(z<l\le V\). Write \(\theta_l(a)=\Pr_{q\in S}(q\equiv a\bmod l)\), and call classes of mass at least \(\lambda^{-4}\) heavy, including zero if it qualifies. Write \(\rho_l\) for the total heavy mass, and \(\rho_l^\times\) for its nonzero part. We claim
\[
             \sum_l\rho_l\log l\le (A+o(1))\ell,\qquad
             P=\sum_l\frac{\rho_l}{l-1}
                           \le (C+o(1))/\lambda.                      \tag{4}
\]
Indeed for the residue vector on all these primes its largest atom is \(O(L^A/\prod l)\) by the same ordinary counting or Brun–Titchmarsh as in R69 (4). The joint entropy is at least \(\sum_l\log l-A\ell-O(1)\). The l-th entropy is at most
\[
 (1-\rho_l)\log l+4\rho_l\log\lambda+H_2(\rho_l)
       \le\log l-\rho_l(\log l-O(\log\lambda)),
\]
where \(H_2\) is the binary entropy in nats. We used \(\rho_l=0\) or \(\rho_l\ge\lambda^{-4}\). As \(\log l\ge\log(c\ell)\), subadditivity proves the first bound. For the second, the fractional knapsack with ratio \(1/((l-1)\log l)\) decreasing fills the smallest primes first. PNT places its last prime at most at \((c+A+o(1))\ell\), giving (4).

Write \(\Delta=\sum_l 1/l=O_{D,c}(\log\lambda/\lambda)\), and let \(R_l=\theta_l(-h/(Wd)\bmod l)\), decomposed into \(R_l^{\rm heavy}\) and \(R_l^{\rm light}\) according to the sampled class. Fixed-coordinate uniformity from R69 §2 applies. Thus
\[
 \begin{split}
 \mathbb E\sum_l R_l^{\rm heavy}&=\sum_l\frac{\rho_l^\times}{l-1}
                                               +O(L^{-2})\le P+O(L^{-2}),\\
 {\rm Var}\left(\sum_l R_l^{\rm light}\right)
                         &\le \lambda^{-4}\sum_l 1/(l-1)+O(L^{-2}).
 \end{split}                                                         \tag{5}
\]
The deterministic shift satisfies
\[
  a=\Delta-\mathbb E\sum_l R_l^{\rm light}
     =\sum_l\frac{\theta_l(0)+\rho_l^\times}{l-1}+O(1/z)
     \in[-O(1/z),P+O(\lambda^{-4}\Delta+1/z)].
\]
In particular the zero class contributes to a possible excess, not to any prime hole.

Two terms of inclusion-exclusion suffice to give
\[
  \widetilde M-1= a-\sum_l R_l^{\rm heavy}+E,\qquad
                      \mathbb E|E|\ll_{D,c}(\log\lambda/\lambda)^2.  \tag{6}
\]
For clarity, before normalization the surviving fraction differs from \(1-\sum_l R_l\) by an amount between zero and the sum of the pairwise intersection fractions. For each fixed q and pair of primes the latter expectation is at most \(1/((l-1)(l'-1))+O(L^{-10})\), so this costs \(O(\Delta^2+L^{-2})\). Multiplying by \(1+\Delta+O(\Delta^2+1/z)\) costs a further \(O(\Delta^2+1/z)\) in the linear expansion since \(\sum_l\mathbb E R_l\ll\Delta\). The centered light term is bounded in \(L^1\) by (5).

Since \(0\le(1-\widetilde M)_+\le1\), its p-th moment is at most \(P+o(1/\lambda)\). For the excess, put \(x=(\widetilde M-1)_+\le O(\Delta)\). By (6),
\[
 \mathbb E x^p\le (a_+)^p+O_p(\Delta^{p-1}\mathbb E|E|)
                 \le ((C+o(1))/\lambda)^p+o(\lambda^{-p}).
\]
In the first inequality only points with \(x>a_+\) matter, and there \(x-a_+\le |E|\). This step does not require any p-th moment bound on E. Equation (2) and the contraction of positive parts in \(L^p\) prove the upper estimates in (1).

## 4. Common maximizers

Use the same progressions as in [R68 §5](../../round68/lead/extremal.md): \(q\equiv1\) modulo the product of all primes in \((c\ell,(c+A-\xi)\ell]\) with any fixed \(0<\xi<A\), and use primes only in the prime version. With probability at least
\((\log(1+(A-\xi)/c)+o(1))/\lambda\), a whole row is killed at a single prime, so the deficit has value one. This gives the corresponding lower bound for **every** p. Also uniformly over S,
\[
                 \mathbb E F\ge 1-o(1/\lambda).
\]
Indeed (3) of R68 and its one-point unit calculation give a lower bound \(\prod_{l>z}(1-1/(l-1)^2)-O(L^{-\nu})=1-O(1/z)-O(L^{-\nu})\). Hence the expected positive excess is at least the expected deficit minus \(o(1/\lambda)\), and Jensen gives the lower bound for its p-th moment. Let \(\xi\) tend to zero sufficiently slowly. The choice uses only the size and complete killing event, not p.

**Scope check.** Saturation here concerns the separate signs; both statements of (1) remain silent about simultaneous primality at a fixed pair \((d,q)\).
