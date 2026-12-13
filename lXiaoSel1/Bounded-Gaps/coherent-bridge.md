# A coherent bilinear bridge at exactly the required two leg lengths

**Status.** The algebraic reduction and active obstruction below are proved; the coloured analytic estimate is open. This note does **not** invoke a fixed-residue result as if it were a coherent-residue result. Use [trial37.md](trial37.md), (1), (4), (6). It is enough to settle one bilinear estimate over the full two-leg rectangle; no sharp joint cutoff in $q$ is needed.

## 1. A sufficient estimate with much less freedom than arbitrary moduli

Fix $i,w,W,b$ as before. For each $w<p\le X^{.13}$ choose a colour $j(p)\ne i$, and independently choose a side $s(p)\in\{1,2\}$. These assignments may vary with $X$. Use the residue $a$ fixed by (6) for this whole assignment, restricted to each modulus. Consider
\[
 \sum_{d\le X^{.29}}\sum_{e\le X^{.2499}}
  \alpha(d)\beta(e)\,\Delta(Wde,a).                                    \tag{B}
\]
Each weight is squarefree supported and multiplicative, the first on primes of side 1, the second on side 2, and $|\alpha(p)|,|\beta(p)|\le256$. Thus $(d,e)=1$ without an additional coprimality constraint. **If** (B) is $\ll_{w,A} X(\log X)^{-A}$ for every fixed $A$, uniformly in the choices, then (9) of trial37.md holds and $H_1\le168$. In fact only the expectation over uniform independent assignments with the specific weights in §2 is needed. The proof works with any fixed bandwidth retreat covering these exact two exponents.

## 2. Proof of reduction including the overlap terms

Each root profile in (1) is a fixed finite combination of products of coordinate interval indicators. For an integral variable $v$ and an endpoint $X^\gamma$, replace the strict inequality $v<X^\gamma$ by $v<\lceil X^\gamma\rceil-1/2$. This makes the absolute log distance to the endpoint $\gg X^{-.29}$ for every possible $v$. Each variable prior to clipping is a product of primes of size at most $X^{.13}$, hence $|\log v|\ll X^{.13}\log X$. Fourier-expand the sign of the log ratio by
\[
 \mathbf1_{u>0}=\tfrac12+\pi^{-1}\int_{X^{-30}}^{X^{30}}\frac{\sin(\tau u)}{\tau}\,d\tau+
 O(X^{-30}|u|+X^{-30}/|u|).
\]
This is integration by parts at infinity. Thus every cell indicator is a superposition of phases $v^{it}$ of total coefficient variation $O(\log X)$ up to a uniform $O(X^{-29})$ error. The full two-profile cost is $O((\log X)^{73})$, with a constant depending on the finite grid. The variation bound is for a signed integral, not a claim about a small number of cells.

Before this Fourier expansion, allocate a prime to side 1 if the first label selected a divisibility indicator at this prime, even if the second also did. Allocate it to side 2 if only the second label selected. Discard incompatible double indicators. Insert $d\le X^{.29}, e\le X^{.2499}$ for the selected products: these restrictions were automatic for every original term. They will stay in place during separation. In particular no decomposition into separate gcd dyads is being assumed summable.

At fixed Fourier parameters write $z_j=p^{it_j}$, $v_j=p^{iu_j}$ for the two label phases at $p$, with $v_i=0$ at the omitted coordinate. Put
\[
 c=\frac p{p-1},\quad A_0=1+\frac{\sum_j z_j}{p-1},\qquad
 B_0=1+\frac{\sum_j v_j}{p-1}.
\]
Under actual detection or its arithmetic model the local product is exactly
\[
 A_0 B_0\left(1+\sum_{j\ne i}(u_{p,j}+v'_{p,j})\mathbf1_{p\mid n+h_j}\right),
\quad
 u_{p,j}=-\frac{c z_j}{A_0}\left(1-\frac{c v_j}{B_0}\right),\qquad
 v'_{p,j}=-\frac{c v_j}{B_0}.                                                \tag{C}
\]
The first coefficient records all side-1 selections, including $+c^2 z_j v_j/(A_0 B_0)$ from selecting twice. The second records the side-2-only choices. This uses the mutual exclusion of different colours and idempotence of one colour, not disjointness of the two **original** root labels. It retains the full multiplicity of unselected labels in the constant terms. Since $p>176$, $|A_0|,|B_0|\ge1-37/178$, $|u_{p,j}|<3$, $|v'_{p,j}|<2$, and $\prod|A_0B_0|\ll(\log X)^{73}$.

Select each colour-side combination independently for each prime with probability $1/72$. Define on the chosen side
\[
 \alpha(p)=72u_{p,j(p)}\quad\text{or}\quad\beta(p)=72v'_{p,j(p)}
\]
and set the weight on the other side to zero. Both multiplicative extensions satisfy $|\alpha(d)|\le\tau(d)^8,\ |\beta(e)|\le\tau(e)^8$. Averaging (B) with these weights exactly restores the expansion of (C) with its two size cutoffs and sign. The primorial class is fixed. There is no need to pay the number of assignments because this is an **expectation**. Conversely, uniformity on only one constant colour is not enough.

The Fourier truncation error remains negligible after summation: before grouping, the total absolute contribution at fixed $q=de$ of label coefficients with unit profile envelope is $\ll(\log X)^{C_0} C_0^{\omega(q)}$ by trial37.md §4, now allowing the two side choices. Also $|\Delta(Wq,a)|\ll X(\log X)^2/q$. Their product summed over $q\le X^{.5399}$ times $O(X^{-29})$ is negligible. Taking $A$ sufficiently large absorbs both polylogarithmic variations. This proves the full mixed transfer from (B); BV on the smaller companion square remains as in trial37.md. The same argument allows arbitrary cancellations in the unknown region; (B) is sufficient, not asserted necessary.

## 3. The tempting comparison, and the precise obstruction

[Runbo Li, arXiv:2611.29075v2, Theorem 1.1(IV), pp. 2–3](https://arxiv.org/pdf/2611.29075v2#page=3), states a bilinear assertion **for a fixed nonzero integer** $a$. The v1 file does not supply this version of the theorem. Its size tests are $Q_2\le X^{1/4-\epsilon}, Q_1^6 Q_2\le X^{2-\epsilon}$; for $Q_1=WX^{.29}$, $Q_2=X^{.2499}$ the exponent margins before the fixed wheel are $.0001$ and $.0101$, respectively. One can support the first sequence on $Wd$ and absorb $W$ there. Dyadic endpoints and partial summation convert a corresponding $\pi$ estimate to the log-prime one; higher powers are negligible here by the squarefree check in trial37.md. But §1 requires the actual CRT colours. A global CRT representative depending on $X$ is not a fixed integer, and the original implied constant is allowed to depend on $a$.

**An indispensable test of any automatic fixed-residue substitution.** Take three primes in the exponent interval $(.09642,.09643]$ and two in $(.12457,.12459]$. Their product has exponent in $(.53840,.53847]$. Colour two of the first three and **both** of the last two by $j_1\ne i$, and the remaining prime by another $j_2\ne i,j_1$. The two roots can take the three smaller and two larger primes respectively: each occupied coordinate is below $Ch$, and the whole-root indices lie in 16340–16343, the retained indices in 14074–14077. The archived $F$ is positive throughout; use $j=0$ in (1) for $V_i$. Even the smallest selected prime cannot be selected twice, since $.53840+.09642>.5399$. Therefore all surviving selected terms in the **collected** original coefficient have the same negative sign (five selections), so this coefficient is nonzero.

An integer representative would have to equal $h_i-h_{j_1}$ modulo a divisor exceeding $X^{.44198}$, but cannot equal that integer exactly, since the $j_2$ requirement differs by a nonzero integer of magnitude at most 168. Every representative has magnitude $>X^{.44198}-176$. This is an active two-colour obstruction near the top of the actual band, not an example for an artificially unrestricted family. It rules out a direct use of fixed-$a$ uniformity, not a possible new proof for such residues. Neither the packet test nor the small-$y$ full-prime distribution in OAI Corollary 2.19 covers this band.

## 4. Scope of the source check

No analytic result of Li is assumed in the conditional proposition. A minor separate consistency issue: in v2 p. 37 just before the paragraph applying (c1), (c2), the displayed identity with $\theta-\rho_4(7/32)-\rho_2$ fails at $(\theta_1,\theta_2)=(.29,.2499)$: the left side is $48347/1500000>0$. Replacing the final $\rho_2$ there by $\theta_2$ gives the stated right side $\theta_1+(\theta_2-1)/2=-1701/20000$. The subsequent argument appears not to require the erroneous identity; this is **not** a refutation of that theorem and does not repair the separate fixed-residue gap.

Run **py -3 -B bridge_check.py** for parameter, local identity spot checks, and exact active-box checks. Pinned source/2611.29075v2.pdf SHA256 5fbfe6a61b67dbf3e6af909aa8add2671dfab36d76385a6f8d72971c0b168ac1; source/li-check-p37.png is the relevant excerpt for local review.
