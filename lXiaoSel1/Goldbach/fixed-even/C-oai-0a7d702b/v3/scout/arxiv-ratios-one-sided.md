# One-sided fixed-integer Goldbach tests from ratios and spectral projection

V3 batch 01, 2026-12-12. Source inspection and paper derivations. The first-round [`scout-arxiv.md`](../../scout-arxiv.md) already matched the three statistics and their hypotheses. This increment extracts the signed error in the ratios proof, supplies an explicit Mellin-compatible minorant for the central window, and records exactly which error boundary would force a prime pair. All arithmetic sums count ordered pairs.

## A signed integral for one fixed even integer

Pin Gou–Wang–Xu to [arXiv:2611.18825v1, full PDF](https://arxiv.org/pdf/2611.18825v1). Fix $0<\eta<1/8$, $\sigma=1/2+\eta$, and assume Dirichlet GRH for conductors dividing the even integer $N$, including RH for the conductor-one principal term. Write $s=\sigma+ix$, $t=\sigma+iy$ and $z=s+t-1$. For $q\mid N$, $q>1$, define

\[
A_q(s,t)=\sum_{\chi\bmod q}^{*}\chi(-1)\frac{L'}{L}(s,\chi)\frac{L'}{L}(t,\bar\chi),\qquad
M_q(s,t)=\Delta(q)P_q(z)+\bigl(M_0(q)X_{q,0}(s)X_{q,0}(t)-M_1(q)X_{q,1}(s)X_{q,1}(t)\bigr)C_q(z).
\]

$M_q$ is their parity-weighted main term in (3.10), $M_0,M_1$ count primitive characters of each parity, and $\Delta=M_0-M_1$. For a fixed real two-variable weight $V$, write $\mathcal V$ for its double Mellin transform and $F(x)=\int_0^xV(u,x-u)\,du$. Take the weight decay and Mellin regularity specified just before (3.12), with $\lambda=\mu=0$. Retain the main-term error with its sign:

\[
\mathcal E_{N,V}=\frac{N^{2\eta}}{(2\pi)^2\varphi(N)}\Re\sum_{\substack{q\mid N\\q>1}}\int_{\mathbb R^2}
 e^{i(x+y)\log N}\mathcal V(s,t)\,[A_q(s,t)-M_q(s,t)]\,dx\,dy.
\]

The proof of (3.12), keeping that integral instead of replacing it by a bound, gives

\[
\frac{1}{N}\sum_{N\mid m+n}\Lambda(m)\Lambda(n)V(m/N,n/N)
 =\sum_{k\ge1}\mathfrak S(kN)F(k)+\mathcal E_{N,V}+O_{V,\eta,\varepsilon}(N^{-1/2+\eta+\varepsilon}).
\tag{A}
\]

The source proof gives unnormalized $O(N^{\sigma+\varepsilon})$ for the omitted Euler factors and shifted principal-character integrals, $O(N^{2\eta+\varepsilon})$ for the primitive parity-imbalance main terms, and $O(N^{1/4+\varepsilon})$ for the remaining conductor-one contour. The double principal residue cancels the conductor-one residue. These three errors divide by $N$ in (A). Here the normalized Mellin factor is $N^{2\sigma}/(N\varphi(N))=N^{2\eta}/\varphi(N)$. Character orthogonality uses the twist $\chi(-1)$, and inducing primitive characters puts precisely the divisors $q\mid N$ into the sum. [GWX, §3.3, (3.9)–(3.13) and proof](https://arxiv.org/html/2611.18825v1#S3.SS3), [§2.6, especially (2.21)](https://arxiv.org/html/2611.18825v1#S2.SS6).

If the input is supplied in ratios language, let $E$ and $E^\vee$ be the untwisted and reflected ratios errors in (3.2), at numerator arguments $a=s+u$, $b=t+v$. The bracket $A_q-M_q$ is exactly the mixed derivative at $u=v=0$ of $(2E^\vee-(h_0+h_1)E)/(h_0-h_1)$ from (3.3). The derivative acts on the whole quotient. GWX use Cauchy on two numerator disks, control the resulting absolute integral separately for every $q$, group the conductors, and obtain the stronger two-sided error $O(N^{-\omega+2\eta+\varepsilon})$ in the normalized count. Hypothesis 1.1 provides those inputs at all conductors and on critical-line numerator shifts, and (3.26) transfers them to the shifted disks. Formula (A) would accept a single lower bound on $\mathcal E_{N,V}$ for each $N$, with all conductor cancellations retained. The bound on that signed integral is still open under GRH alone. [GWX, (3.2)–(3.8), (3.10), (3.26)](https://arxiv.org/html/2611.18825v1#S3).

## An explicit test for a central smooth window

Let $w(v)=e^{20(1-v)}(\sin(\pi(v-1))/(\pi(v-1)))^2$ be the exact filter from GWX (3.19), with its removable value at $v=1$. Define

\[
P(a)=a^4(a-2/9),\qquad V(u,v)=P(uv)w(u+v),\qquad c_*=F(1)=\frac{\mathrm B(5,5)}{198}=\frac{1}{124740}.
\]

The beta integral gives $F(1)=\mathrm B(6,6)-(2/9)\mathrm B(5,5)$ and $\mathrm B(6,6)/\mathrm B(5,5)=5/22$. At integer $k\ge 2$, $F(k)=0$, and on $u+v=1$, $P(uv)>0$ precisely for $u\in(1/3,2/3)$. Fix one $0\le W\le 1$, smooth and symmetric about $1/2$, equal to one on $[1/3,2/3]$ and with support compactly contained in $(1/4,3/4)$. Then $P(u(1-u))\le W(u)W(1-u)$ for $0\le u\le1$. Within the central interval, $0\le P(u(1-u))\le(1/4)^4/36<1$. Outside it, $P$ is nonpositive. Thus the left side of (A) is an exact signed minorant of the plan's interior weighted count, and its main term is $c_*\mathfrak S(N)$. [GWX’s exact filter, (3.19)–(3.22)](https://arxiv.org/html/2611.18825v1#S3.SS5).

For $r=4,5$ let $V_r(u,v)=(uv)^r w(u+v)$. Changing variables to $y=u+v$, $x=u/(u+v)$ gives

\[
\mathcal V_r(s,t)=\frac{\Gamma(s+r)\Gamma(t+r)}{\Gamma(s+t+2r)}\widetilde w(s+t+2r),\qquad
F_r(y)=\mathrm B(r+1,r+1)y^{2r+1}w(y).
\]

Here $V=V_5-(2/9)V_4$. The prescribed bounds for (3.12) hold for this fixed weight. On the positive quadrant $w(u+v)$ dominates all polynomial factors at infinity and $w(y)=O(y^2)$ at zero. Rotation to argument $\pm1$ gives $\widetilde w(b+i\tau)\ll e^{-|\tau|}$ on compact substrips of $b>-2$ by (3.21). The beta quotient has exponential factor $e^{-(\pi/2)(|x|+|y|-|x+y|)}$ and polynomial factors on all the fixed strips being used. Their product gives $\mathcal V_r\ll(1+|x|+|y|)^C e^{-|x|-|y|}$, including in the rectangles needed for (3.13). The identity for $F_r$ gives the same strip decay for its Mellin transform in one variable. Dividing by $h_0-h_1$ in (3.4) replaces each shifted gamma factor by a ratio with polynomial growth, and the reciprocal $\sin(\pi z/2)$ cancels the exponential growth from the inverse gamma denominator. In the other parity quotient the extra exponential is bounded by $e^{(\pi/2)(|x-y|-|x|-|y|)}\le1$. The same mixed-derivative bound as (3.23) follows with a possibly larger polynomial exponent, so even the original GWX ratios hypothesis applies directly to this particular minorant. [GWX, §§3.1 and 3.5, (3.3)–(3.4), (3.21)–(3.24)](https://arxiv.org/html/2611.18825v1#S3.SS5).

For a normalized positive margin $\tau_N$, the input sufficient for prime positivity is

\[
\mathcal E_{N,V}\ ≥\ -c_*\mathfrak S(N)+\tau_N+C_{V,\eta,\varepsilon}N^{-1/2+\eta+\varepsilon}
 +C_V N^{-1/2}(\log(2N))^2.
\tag{B}
\]

The last term pays for all pairs involving higher prime powers, and the preceding term pays for (A). The bound $O(\sqrt N)$ for the number of proper prime powers follows by the square term and $O(\log N)$ possible higher exponents, each contributing at most $N^{1/3}$. A positive weighted prime sum for $V$ forces a pair in $(N/3,2N/3)$. Alternatively, apply Liu's Prop. 2.3 to the chosen $W$ and include its $O_{W,\varepsilon}(N^{-1/2+\varepsilon})$ error. At the plan's margin $N^{-1/2+\delta}$, one can fix $\eta+\varepsilon<\delta$ and require a margin of twice that size in (B) before the error allowances. A fixed fractional margin such as $\mathcal E_{N,V}\ge -c_*\mathfrak S(N)/2$ also suffices. This minorant proves a conditional transfer for a concrete central band. It supplies no lower bound for the unestimated signed integral and need not detect a pair outside that band. [Liu, Proposition 2.3, p. 11](https://hexagonmath.org/pdf/2612.01049v1#page=11).

## Which regions of the integral matter

By GWX (2.21) and the individual main-term estimates immediately after (3.10), $|A_q-M_q|\ll_{\eta,\varepsilon} q^{1+\varepsilon}(1+|x|+|y|)^C$ on the chosen lines. Multiplying by the exponential Mellin decay gives the following two truncations with no ratios hypothesis.

- Conductors $q\mid N$, $q\le N^\theta$, contribute $O_{V,\eta,\varepsilon}(N^{-1+2\eta+\theta+\varepsilon})$ to $\mathcal E_{N,V}$. This uses $\tau(N),N/\varphi(N)\ll_\varepsilon N^\varepsilon$. Every $\theta<1-2\eta$ is admissible for an $o(1)$ error after choosing sufficiently small $\varepsilon$. For $o(N^{-1/2+\delta})$, require $\theta<1/2+\delta-2\eta$.
- The complement of $|x|,|y|\le H$ contributes $O_{V,\eta,\varepsilon}(N^{2\eta+\varepsilon}(1+H)^C e^{-H})$. One may take $H=A\log N$ with fixed $A>2\eta$ for $o(1)$, or $A>2\eta+1/2-\delta$ for the indicated power margin, with $\varepsilon$ smaller than the strict gap. The surviving problem is signed cancellation among large primitive divisors of the represented integer, including composite conductors, at these logarithmic heights. [GWX, (2.21), (3.10), (3.21)–(3.23)](https://arxiv.org/html/2611.18825v1#S3.SS5).

## The finite-integer spectral threshold in Li–Liu

The 10 December manuscript's Theorem 8.2 uses $D(N)$ for the exact diagonal, $C_\varphi(N)$ for the odd-zero second moment, $\Delta_\varphi(N)$ for its explicit-formula replacement error, and $H_\varphi(N)=2\|\varphi\|_\infty^2 J_\varphi(N)\log^2N/N$ for the higher-prime-power allowance. From (8.1), (8.4), and (8.10), its proof gives

\[
G_{\rm prime}(N)\ge D(N)-C_\varphi(N)-\Delta_\varphi(N)-H_\varphi(N).
\]

Although (8.8) posits an absolute approximation, the proof uses only the upper bound $C_\varphi\le D-c_\varphi\mathfrak S+\eta_0$. Hence the direct threshold for margin $\tau_N>0$ is $C_\varphi\le D-\Delta_\varphi-H_\varphi-\tau_N$. Equivalently at the arithmetic residual, (7.17) gives the sufficient single-vector bound $\langle T_Nv_N,v_N\rangle\le c_\varphi\mathfrak S(N)-H_\varphi(N)-\tau_N$, with $N>e^{10}$ as required there. The exact residual identity avoids $\Delta_\varphi$, while (8.8) keeps the exact diagonal to avoid a diagonal approximation. Proposition 8.1 proves $\Delta_\varphi\ll_\varphi N^{-1/2}\log^{3/2}N$. This gives the same usable margin scale as (A). On the spectral side, the threshold controls one scalar at one modulus. It is a quantitative criterion whose upper bound still needs proof. [Li–Liu, Theorem 7.1 and (7.17), p. 52](https://hexagonmath.org/pdf/2612.01076v1#page=52), [Proposition 8.1 and Theorem 8.2, pp. 54–56](https://hexagonmath.org/pdf/2612.01076v1#page=54).

## What the two editions prescribe in Hypothesis S

Both editions have the same Hypothesis S at (1.7), p. 4. They say “Fix beforehand a positive function” $h(N)\to\infty$ with eventual width $\eta_N=h(N)^2\log^3N/[N\mathfrak S(N)]\le1/4$. For every sufficiently large even $N$ satisfying GRH$(N)$, the prescribed zero-free region is the open half-plane $\Re q>1-\eta_N$. Both Theorems 1.1 take S with the prescribed $h$. The displayed S is a proposition about that fixed $h$. To use it for all sufficiently large even integers one needs a single admissible function for which it holds, plus GRH along those integers. A failure result for particular $h$ does not settle that existential question. Both versions give the identical norm dictionary (2.28), namely

\[
\mathrm S(N;h)\quad\Longleftrightarrow\quad
\|T_N\|\le \frac{\mathfrak S(N)}{2h(N)\sqrt{1-\eta_N}}.
\]

For the main strip $1/\log N<\Re s<1/8$, the existential statement is therefore equivalent to $\|T_N\|/\mathfrak S(N)\to0$ along the eligible even integers. The forward direction uses $1-\eta_N\ge3/4$ and $h\to\infty$. Conversely, write $g_N=\|T_N\|/\mathfrak S(N)$ and take $h(N)=\min((4g_N)^{-1},\sqrt{N\mathfrak S(N)/(4\log^3N)})$ on eligible integers, interpreting the first term as infinity when $g_N=0$. Both entries tend to infinity, and $g_N\le1/(4h(N))$ satisfies the dictionary. Extend $h$ on any ineligible integers with the second entry if needed. This is a paper derivation of the equivalence, also identified by Fu. [Original Li–Liu, pp. 4, 12](https://mrc.sdu.edu.cn/__local/6/14/8E/28753731EE31D7635BAF60732C2_0C644604_2CE958.pdf#page=4), [revised Li–Liu, pp. 4, 14](https://hexagonmath.org/pdf/2612.01076v1#page=4), [Fu's source and linked S paper](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean#s--the-existence-question).

The GRH-only width is $\asymp \mathfrak S(N)/(N\log N)$ by the revised Theorem 6.2. For $h=\log N$, S requires $\log^5N/[N\mathfrak S(N)]$. A lower width bound $\eta_N\ge1/(4\log^j N)$ for fixed $j$ requires $h(N)^2\ge N\mathfrak S(N)/(4\log^{j+3}N)$ at those integers, a strictly stronger prescription than $h=\log N$ on that scale. Therefore a verified refutation of the inverse-polylogarithmic widths does not reach $h=\log N$ or the existential assertion. Fu's project explicitly reports the existential question and $h=\log N$ as open, alongside counterexamples to some prescribed functions and a separate R refutation. The 59-page author revision removes the standalone central-line Hypothesis R and uses Theorem 1.2 for the PC equivalence. Searches in the revision for `Leiming`, `Fu,`, and `refutation` surfaced no textual acknowledgment of those refutations. Fu's refutation scope here is read from the authors' public record. This task did not recompile the Lean sources. [Revised Li–Liu, Theorem 6.2](https://hexagonmath.org/pdf/2612.01076v1#page=38), [Fu's paper and source for sparse prescriptions](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/main/Analytic435/SparsePrescriptions.lean), [Yilin Liu's separate R paper](https://hexagonmath.org/2611.00788v1).

## Focused external discovery

The search below was by equation and mathematical mechanism as well as title. Checked the author's PDF or journal full text where available. The correction record's landing page was accessible, while this search tool did not retrieve its PDF. Results here are bounded to the displayed candidates.

| Search terms | Primary hits and precise consumer |
|---|---|
| `2/2 ratios primitive Dirichlet composite conductors fixed modulus logarithmic shifts`; `Wang Xu Harper beyond square-root Conjecture 2.1` | [Wang–Xu, arXiv:2405.04094v2, §2, Conjectures 2.1 and 2.3](https://arxiv.org/html/2405.04094v2#S2) supplies the source of the ratios recipe. Its averaging family has prime conductor and the displayed estimate is a conjecture. It does not bound the signed composite-conductor sum in (B). [GWX’s Hexagon copy](https://hexagonmath.org/2611.00423v1) is another version record for the same authors and title, so is counted once with arXiv. |
| `Hooley pair correlation single prime modulus Travor Liu`; `Kandhil Languasco Moree Dirichlet pair correlation Elliott Halberstam Chowla` | [Liu, Hexagon 2611.00509v1, pp. 6–7, Theorems 3–4](https://hexagonmath.org/pdf/2611.00509v1#page=6) has a same-function statistic but the entire primitive family at a prime modulus. The unconditional theorem is an equivalence with a prime-residue variance and concerns leading order. The plateau application assumes a prime-difference estimate. [Kandhil–Languasco–Moree, journal full text, Theorem 2 and §4](https://link.springer.com/article/10.1007/s00208-026-03383-y) averages across characters via the residue weights and its GRH theorem has $q\le x^{1-\varepsilon}$ and $T\ge x$. It misses the same-function odd restriction, full modulus $N$, bounded zero ordinates, and signed deficit in (B). |
| `Huang Li Goldbach Mobius twisted Elliott Halberstam moving cut correction`; `Sobolev Hölder Zygmund weights arithmetic progressions Möbius`; `conditional results at N-p band-prime cofactors` | [Huang–Li, arXiv:2005.03811v2, Corollary 1, pp. 4–5](https://arxiv.org/pdf/2005.03811v2#page=4) is an alternate fixed-even route, allowing the single residue $N\bmod q$ but assuming a reflected Möbius-twisted EH input. [Ramón Moya’s correction record](https://zenodo.org/records/21939906) reports that a diagonal-only formulation needs a moving-tail estimate, while the original uniform assumption suffices. [Moya, arXiv:2607.09110v2, §1.2 and Theorem 19](https://arxiv.org/pdf/2607.09110v2#page=25) gives weighted explicit formulas for the Möbius-twisted average with GRH and the Gonek–Hejhal negative-moment conjecture. This supplies a zero-sum representation and no sign bound for (B). [Aquila, Hexagon 2611.00959v1, Theorem D, pp. 3–5 and §6.9](https://hexagonmath.org/pdf/2611.00959v1#page=3) still needs the reflected parity-sensitive input RE and the near-full-level distribution estimate $(I'_a)$ for every sufficiently large even $N$. |
| `Goldbach fixed modulus odd character signed pair correlation one sided`; `Fu prescribed Hypothesis S Li Liu refutation`; `Goldbach spectral hypotheses cumulative kernel arithmetic signed` | [Meng, Hexagon 2611.00966v1, Theorems 1.2 and 1.4, pp. 3–5 and §5](https://hexagonmath.org/pdf/2611.00966v1#page=4) is a relevant independent tool. Theorem 1.2 derives a separate shifted-prime asymptotic from S by polarizing the residual at two supported functions. Theorem 1.4 gives a Fourier–Laplace unitary reformulation as a signed cumulative arithmetic kernel with outer-scale truncation and a small-product window bound. Section 5 supplies divergence results after taking absolute values on the remaining intermediate scale. These results help diagnose whether whole-operator estimates preserve signs. They do not imply (B) or the fixed-vector upper bound in Li–Liu. [Aquila, Additive energy and the exceptional set in Goldbach's problem, Corollary 2](https://hexagonmath.org/pdf/2611.01316v2#page=2) fixes the starting integer while varying a prime-square shift. The exceptional subset of shifts can include a prescribed shift, and shift zero is outside the family. |

The unresolved step is the lower bound in (B) on the surviving large-conductor, signed integral, or an equivalent new upper bound on the fixed-vector projection. The paper checks cover the displayed Mellin identities and threshold transfer. They leave a separate proof review of these derivations, exhaustive literature coverage, derivative error estimates at a moving shift $\eta(N)$, and any Lean or numerical verification outside this report.
