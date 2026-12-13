# R13 · A total-variation prime-power test for a short complementary endpoint

**Paper deduction, conditional on the correctness of the specified source results as mathematics.** This is not a declaration in either upstream repository. No Lean execution or kernel validation is claimed. The small-by-small rectangle alone is an alternative proof of the type of [R11 (1)](../../round11/red/marked-fibers.md), not a second saving to subtract. The extension below is the mixed estimate (3) with **all prime-power rows**, no lower bound on their size, arbitrary bounded multiplicative quotient, and a moving shift. There is still a full logarithm missing on a wide row when its weight is logarithmic.

## 1. Notation, source contract and result

Pin [OurGoldbachProofs/anon-manuscript at ffde79a](https://github.com/OurGoldbachProofs/anon-manuscript/tree/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/00-all-scales-eps-elliott/lean/AllScalesEPSElliott), SHA ffde79a89b96c8f37aa0bcf49f5bcbf573722112, namespace AllScalesEPSElliott. Paths below relative to 00-all-scales-eps-elliott/lean/AllScalesEPSElliott/.

* Stage2Elliott/MainTheorem.lean:14–20, stage2_unnormalized_rate, gives common constants \(A\ge1000,\ 0<\lambda_0\le1/100,\ C>0\). It needs the mod-5 theta, MRT and 007 wordwise inputs, as supplied by the adapters at UnconditionalMain.lean:33–36. At prefix W, the estimate is \(CW\mathcal L_f(W)^{-\lambda_0}\) for one-bounded multiplicative f,g with \(1\le h\le\mathcal L_f(W)^{1/100}\), any progression modulus \(l\ge1\) and residue b. There is no factor 1/l here. See also unconditional_binary_elliott_joint at UnconditionalMain.lean:25–36, where the error is at most twice this scale; use the common witnesses from the proof.
* Stage2Elliott/ElliottScale.lean:12–18, elliottMStar and elliottScaleL: \(\mathcal L_f(W)=\min((\log W)^{1/A},\exp(M^*(f,W)/40))\). The infimum defining \(M^*\) is of the squared pretentious distance at \(W/2\), over positive integer moduli \(q\le(\log(2W^2))^{1/125}\), all Dirichlet characters and real \(|t|\le W^2\). At a prime its summand changes by at most \(|f(p)-f'(p)|/p\). Stage2Elliott/CaseOneProgression.lean:12–13, elliottProgressionSum, uses ordinary product \(f(m)g(m+h)\) on \(1\le m\le\lfloor W\rfloor,\ m\equiv b\bmod l\).
* Stage2Elliott/RoughNumberElliott.lean:183–185,225,245,260–264,312–315 extracts \(M^*(\mu,W)\ge(\log\log W)/64\) eventually, using elliott_high_frequency_distance with the additional Coleman–VK input and the PNT input derived from mod-5 theta. These are the inputs supplied by UnconditionalMain.lean:114–118. We need this **intermediate bound**, not a claim that an arbitrary deformation is itself Möbius. Details of the source chain are separate from the deduction.

Let \(L=\log X,\ U=\log L,\ \sigma=\min(1/A,1/5120),\ c_0=\sigma\lambda_0,\ \delta=c_0/40,\ Y=\exp(L^\delta)\). These are existence constants only; they are not identified with the constants of R11. Let \(X\le W\le2X,\ 1\le h\le L^{\sigma/100}\), any \(l\ge1,\ b\bmod l\). Write \(\sum^*\) for \(X<m\le W,\ m\equiv b\bmod l\), and \(n=m+h\). Define
\[
 T_Y(m)=\sum_{B\mid m,\ B\le Y}\mu(m/B)\log B.
\]
The cutoff may be reduced independently on either axis to an arbitrary real in \([1,Y]\), keeping the same estimate. In every estimate one can also insert a fixed smooth weight \(V(m/X)\), by partial summation. Uniformly for any complex one-bounded multiplicative g, even depending on X, we get
\[
 \left|\sum{}^* T_Y(m) g(n)\right|+
 \left|\sum{}^* T_Y(m)T_Y(n)\right|\ll X L^{-5\delta}.
 \tag{1}
\]
The following strengthening is the point of this note. For the same g across the rows, arbitrary complex \(|a_{p^j}|\le1\),
\[
 \left|\sum{}^* T_Y(m)\sum_{\substack{p^j\mid n\\j\ge1}}
          a_{p^j}\,g(n/p^j)\right| \ll X L^{-4\delta}.
 \tag{2}
\]
Thus, by choosing a separate conjugate phase for every row,
\[
 \boxed{\sum_{p^j\le3X,\ j\ge1}
       \left|\sum{}^*_{p^j\mid n} T_Y(m)\,g(n/p^j)\right|
       \ll X L^{-4\delta}.} \tag{3}
\]
In (3) p is prime and \(\sum{}^*_{p^j\mid n}\) means restriction of the star sum, not a new summation over n. This permits arbitrary moving subfamilies, but not an independent g in each row.

## 2. Uniform mixed and double Fourier estimates

For real s let
\[
 F_s(m)=\sum_{B\mid m,\ P^+(B)\le Y}\mu(m/B) B^{is},
 \qquad K_Y(m)=\omega_{\le Y}(m).
\]
The summand for 1 is included. The multiplicative local value at \(p^a,\ a\ge1\) is \(p^{ias}-p^{i(a-1)s}\) if \(p\le Y\), and exactly \(\mu(p^a)\) otherwise. For every real angle \(\theta\), \(f_{s,\theta}(m)=F_s(m)(e^{i\theta}/2)^{K_Y(m)}\) is one-bounded multiplicative. For any prefix \(W\in[X,2X]\),
\[
 M^*(f_{s,\theta},W)\ge M^*(\mu,W)-2\sum_{p\le Y}1/p
 \ge(\log\log W)/128
\]
eventually, by Mertens and \(2\delta<1/128\). Hence \(\mathcal L_f(W)\ge(\log W)^\sigma\). Subtraction of the W and X prefixes gives
\[
 \left|\sum{}^* F_s(m)H(n)(e^{i\theta}/2)^K\right|
 \ll XL^{-c_0},
\]
where either \(H=g,\ K=K_Y(m)\), or \(H=F_t,\ K=K_Y(m)+K_Y(n)\) with t arbitrary real. This step uses uniformity in the **second** endpoint without imposing nonpretentiousness on it, and in the first without requiring completely multiplicative extensions at prime powers.

Take \(K_0=\lceil24\delta U/\log2\rceil\). Fourier coefficient extraction in \(\theta\), summing \(2^k\) for \(k\le K_0\), costs \(O(L^{24\delta})\). For the complementary terms use \(|F_s(m)H(n)|\le2^K\), and
\[
 \sum_{m\le3X}16^{K_Y(m)}
 \le 3X\prod_{p\le Y}(1+15/p)\ll XL^{15\delta}.
\]
Indeed expand by squarefree divisors and replace the floor by its argument. Cauchy on the full interval gives \(\sum{}^*_{K>K_0}2^K\le2^{-K_0}\sum{}^*4^K\ll XL^{-9\delta}\). This proves, uniformly in s,t,g,
\[
 \left|\sum{}^* F_s(m)H(n)\right|\ll XL^{-9\delta}. \tag{4}
\]

For clarity, a sharp cutoff of actual B can be imposed with no arithmetic smoothing error. Put \(R=\log Y\), \(1\le N\le Y\) integral. Take a fixed smooth nondecreasing step \(\psi\) equal to zero on \((-\infty,0]\) and one on \([1,\infty)\). Set
\[
 w_N(v)=v\,\psi(v+1)\left[1-\psi\big(4Y(v-\log N)\big)\right].
\]
Since \(\log(1+1/N)>1/(4Y)\), \(w_N(\log B)=\log B\,1_{B\le N}\) for every positive integer B. Its \(L^1\) norm is \(O(R^2)\), its first derivative has norm \(O(R)\), and its second \(O(YR)\), for R large. Two integrations by parts bound its Fourier transform by \(O(\min(R^2,R/|s|,YR/s^2))\); splitting at 1 and Y gives \(L^1\)-cost \(O(R^2)\). Inversion applied once or twice to (4) proves (1). No frequency cutoff in the Elliott theorem is being enlarged: the twists \(B^{is}\) affect primes **only up to Y** in f, and the distance comparison is uniform for every s.

## 3. All prime powers by bounded interpolation

The key is to interpolate inside the unit disk first and differentiate **after** cutting off the degree. Write \(J=\lceil20U/\log2\rceil\). For \(0\le t\le1\), on each prime power set
\[
 g_{t,a}(p^k)=(1-t)g(p^k)+\frac{t}{J}
     \sum_{j=1}^{\min(k,J)}a_{p^j}g(p^{k-j}), \quad g_{t,a}(1)=1,
\]
and extend multiplicatively. It is one-bounded, as is \(g_{t,0}\). The case of g identically zero is immediate; otherwise \(g(1)=1\). On each n the difference is polynomial in t of degree at most \(\omega(n)\); multiplying its derivative at zero by J gives exactly \(\sum_{p^j\mid n,\ 1\le j\le J} a_{p^j}g(n/p^j)\). This is a polynomial identity, with no division by g at zeros.

For \(n\le3X\), the exceptional set \(\omega(n)>J\) has size \(O(XL^{-19})\), since \(\sum_{n\le3X}2^{\omega(n)}\ll XL\). Also \(\#\{n\le3X:p^j\mid n\text{ for some }j>J\}\ll X\sum_{p,j>J}p^{-j}\ll XL^{-20}\), where the sum is over all primes and exponents \(j>J\). Here \(\sum_{k\ge2}k^{-J-1}=O(2^{-J})\). Since \(|T_Y(m)|\le L^\delta 2^{K_Y(m)}\),
\[
 \sum_{m\le3X}|T_Y(m)|^2\ll XL^{5\delta}.
\]
Cauchy therefore makes either exceptional set negligible even paying \(O(L)\) per n for all prime-power divisors, since \(\Omega(n)\le\log(3X)/\log2\). These absolute estimates can be applied **after** (1); no nonmultiplicative cutoff is fed to Elliott.

Consequently the polynomial
\[
 P_a(t)=\sum{}^*_{\omega(n)\le J} T_Y(m)\big(g_{t,a}(n)-g_{t,0}(n)\big)
\]
has degree \(\le J\) and sup norm \(O(XL^{-5\delta})\) on \([0,1]\). The endpoint derivative costs \(O(J^2)\) by Markov's inequality, taking the real part after rotating the derivative. Even \(O(J^3)\) suffices and follows directly: \(P_a((1+\cos u)/2)\) has frequencies \(|k|\le J\), each coefficient at most the sup norm, and its second derivative at \(\pi\) is \(P_a'(0)/2\). Multiplying by J and absorbing \(J^4\ll_\delta L^\delta\) proves (2), after restoring both tails. This explains why no lower cutoff such as \(p>X^\epsilon\) is necessary. Equation (3) follows by duality, also for the smooth version.

## 4. Actual determinant and limitations

Take \(h=2,\ l=2,\ b=1,\ g=\mu\). On the prime rows of (3) we obtain
\[
 \sum_{Q\le3X,\ Q\ {\rm prime}}
 \left|\sum_{\substack{Bd+2=Qe\\X<Bd\le W,\ Bd\ {\rm odd}\\B\le Y}}
                   \mu(d)\mu(e)\log B\right|\ll XL^{-4\delta}. \tag{5}
\]
These are true determinant-two fibers summed with a common prime Q summed **outside** the absolute value; the B sum is **inside**. Repeating with prime powers is equally valid. Inserting \(\log Q\) costs at most \(L^\delta\) for \(Q\le Y\), but potentially \(O(L)\) for \(Q\asymp X^a\) with fixed a. On wide Q the result thus gives neither \(o(X)\) for the original double logarithmic weight nor a prime-pair estimate. Equation (1) covers all **integer** \(B,Q\le Y\) with both recentered logs, not the unrecentered two-log weight in an older decomposition. Neither a projected squarefree-composite restriction nor an individual B estimate is being inferred. In particular (5) is stated for the full unconditioned divisor identity.

Compared with [R11 §7](../../round11/red/marked-fibers.md) this changes bounded-degree interpolation on a fixed macroscopic prime band to a growing degree on the entire prime-power set with one arbitrary multiplicative quotient. The mixed estimate is not a bound against arbitrary coefficients jointly in B and Q. The constants in the two derivations are not numerically ordered. In [R12 §1](../../round12/sieve/smooth-composite-mass.md) the **full** T vanishes on primes, and loses only small absolute mass at a small factor; controlling a truncated block before cancellations is not a second saving against that absolute estimate.
