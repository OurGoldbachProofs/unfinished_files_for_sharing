# A zero-erasure correction to the ordinary denominator

**Research note.** The numerical improvement here is a small one, on the
same 37-shift candidate as [max-kernel.md](max-kernel.md). No sign has
been proved for its three-prime sum; **this is not a proof of 168**.
The point of the construction is to lower the denominator while preserving
the physical trial *exactly on every prime detection*, despite the gates.
This does not require extending any mixed distribution estimate.

## 1. Finite classes and physical application

Use [section7.md](section7.md) §1 with [section9.txt](section9.txt) and
normalize its two radial rows by $10^{13}$ (a common scaling, also used
for the companion). Thus $k=37,\ N=32768,\ R=.287,\ h=R/N,\ n=N-36$.
Write $x_i=\lfloor\log_X d_i/h\rfloor$ and $s=\sum x_i$. On
$\{0,\ldots,n-1\}^k$ write
\[
 U(x)=1_{s<n}\sum_{\ell=0,1} F_\ell(s)\prod_i g_\ell(x_i),
 \quad I=h^k\sum_x |U(x)|^2.
\]
Here $F$ is the pair of normalized radial rows, and $g_0,g_1$ are the
midpoint factors with common slope 175 and floors $1/25,3/50$,
rounded down to units $10^{-9}$ by section9.py and pin37.py (the raw
coordinate function is $b+(1-b)/(1+175(x+1/2)/N)$).

Let $\mathcal K$ consist of arrays $B$ supported on $s\le n$ with
$\sum_{x_i}B(x)=0$ for each choice of $i$ and all the remaining
indices. Denote orthogonal projection in the counting norm by $P$.
The claim is that the original gated root can be changed to a new
physical root for which

* all individual values at every prime detection are unchanged;
* the ordinary square in the notation of section7 costs at most
  \[
     M\left(I-\tfrac12 h^k\|P U\|^2+O(1/w)+o_w(1)\right).                   \tag{1}
  \]

For that purpose use $B=P U$. On coordinate cell $j$ let $\mu_j$ be
$K^{-1}\sum_{d}1/\varphi(d)$ over squarefree $d$ prime to the wheel
and in this cell. The usual one-variable harmonic asymptotic gives
$\mu_j=h+o_w(1)$ for each $j$; the primes in these coordinates are
automatically at most $X^R$. For large $X$ all masses are nonzero.
Add to the old physical root the correction
\[
 -\tfrac12\sum_{\mathbf d}B(x)\prod_i
  \left(\frac{h}{\mu_{x_i}}\prod_{p\mid d_i}\psi_{p,i}(a)\right),
 \qquad
 \psi_{p,i}(a)=\frac{1-p1_{p\mid a+h_i}}{p-1}.                              \tag{2}
\]
Here $a$ stands for the translate variable. For this term only, **allow
repeated primes in different coordinates**, retaining squarefreeness
inside each coordinate. Do not apply the old gates to this correction.
At a genuine prime $a+h_i>X^R$ the $i$-th coordinate has inner product
$1/\varphi(d_i)$ in (2), so its cell sum is exactly $K h$ independently
of the other coordinates. This proves the first claim pointwise. In
particular one may evaluate the prime numerator with the **old** root
before making any of its previous reductions. There is no assertion that
(2) vanishes at the three-prime test integers.

The ordinary square still uses CRT: each product has size at most
$X^{(n+k)h}<X^{.288}$, so even two such products leave ample slack
for the floor errors. In fact the total absolute coefficients after
expanding the divisibility masks per tuple are $X^{o(1)}$, and
the number of ordered tuple pairs is $O(X^{.576+o(1)})$ by the
fixed-fold divisor bound. At $p>w$ the single local mean is zero,
the repeated same coordinate in two labels gives $1/(p-1)$,
and a product with two different coordinates represented has mean
$O_k(1/p^2)$ even if one or both are repeated. Indeed at most one
coordinate can hit; there the product is $O_k(1/p)$ with probability
$O_k(1/p)$, and otherwise it is $O_k(1/p^2)$. Thus the sum of local
absolute means is at most $1+k/(p-1)+O_k(1/p^2)$. Telescoping costs
$O(K^k/w)$ to drop all local terms with two different coordinates
and to restore the unrestricted independent coordinate law in the
diagonal. This also justifies discarding the original pairwise
coprimality restriction on the diagonal. Coefficients are uniformly
bounded for this fixed finite grid. The factors $h/\mu_j$ tend to 1
uniformly on it at fixed $w$.

In the resulting diagonal norm let $\Delta$ be the original $U$
times the gate failure indicator on the independent labels. Its
value may depend on more than the cells. Since $\langle U,\Delta\rangle
=\|\Delta\|^2$, completing the square gives
\[
 \|U-\Delta-B/2\|^2
 =\|U\|^2-\tfrac34\|B\|^2-\|\Delta\|^2+\langle\Delta,B\rangle+o_w(1)
 \le I-\tfrac12 h^k\|P U\|^2+o_w(1).
\]
Norms on the left are for that diagonal law; the last counting norm
has the explicit factor $h^k$. This proves (1) without any independence
between the gates and the projection.

## 2. A weighted family of zero-erasure rows

The ordinary orthonormal basis for $\mathcal K$ consists of the products
of the one-variable rows
\[
    b_y=(y\delta_y-1_{[0,y)})/\sqrt{y(y+1)},\quad
        y\ge1,\qquad \sum_i y_i\le n.
\]
For completeness, eliminate top total degree terms with all indices
positive by these triangular rows. A top coefficient with a zero
index already vanishes by the corresponding marginal condition.
Repeating proves the claim, including on the truncated coordinate cube.
Equivalently the generating polynomial is divisible by every $1-z_i$.
This description is not a numerical recommendation to list the basis.

For a cheap lower bound use $r=199/200$, $S_y=\sum_{j<y}r^j$,
$a_y^2=r S_y/S_{y+1}$ and the rows
\[
 (L f)(y)=a_y\left(f(y)-S_y^{-1}\sum_{0\le x<y}r^{y-1-x}f(x)\right),
 \quad 1\le y<n,\qquad (L f)(0)=0 .                                         \tag{3}
\]
They have zero unweighted sums. The weighted prefix variance identity
with weights $r^{-x}$ gives
$\sum_y r^{-y}|(Lf)(y)|^2\le\sum_x r^{-x}|f(x)|^2$:
the change in variance when adding point $y$ is $r^{-y}a_y^2$
times the squared deviation from the earlier weighted mean. Tensor
the inequality over the $k$ coordinates. Every product row at
$\sum y_i=n$ is supported on $s\le n$ and belongs to $\mathcal K$;
hence for any $V$ supported on $s\le n$,
\[
  \sum_{\sum y_i=n}|L^{\otimes k}V(y)|^2
    =\sum_{\sum y_i=n}|L^{\otimes k}P V(y)|^2
    \le \|P V\|^2.                                                          \tag{4}
\]
A second use without projection bounds the left side by
$\sum_x r^{n-s}|V(x)|^2$, particularly useful for low-radius errors.

## 3. Extracting the jump with signs intact

For each radial row take the degree-six polynomial $p_\ell(u)$ with
coefficients given by P in erase_null.py, in ascending
order and units $10^{-10}$. Write
\[
 V(x)=1_{s\le n}\sum_\ell p_\ell((n-s)/1000)\prod_i g_\ell(x_i),
 \qquad J=1_{s=n} V,\qquad E=U-(V-J).
\]
The three bounds used at output degree $n$ are
\[
\begin{aligned}
 h^k\!\sum_{\sum y_i=n}|L^{\otimes k}J|^2/I&> .0000044507,\\
 \left(h^k\!\sum_{\sum y_i=n}|L^{\otimes k}E|^2/I\right)^{1/2}
    &<.0000021,\\
 \left(h^k\!\sum_{\sum y_i=n}|L^{\otimes k}V|^2/I\right)^{1/2}
    &<2\cdot10^{-15}.
\end{aligned}                                                               \tag{5}
\]
The first uses only diagonal entries of (3), so the numerator is
$h^k\sum_{\ell,m}p_\ell(0)p_m(0)[z^n]
(\sum_{j<n} a_j^2 g_\ell(j)g_m(j)z^j)^k$.
The negative cross term needs an **upper** convolution. The second uses
the last sentence of §2 on each polynomial residual separately: for
index $\ell$ use the square sum over $s<n$ of
$r^{n-s}|F_\ell(s)-p_\ell((n-s)/1000)|^2$ times
$h^k[z^s](\sum_{j<n}g_\ell(j)^2z^j)^k/I$.

For the third bound first replace $p_\ell$ by $\exp(z(n-s))$,
$|z|=1/2000$. Each output coordinate now uses (3) with each old
term $g_\ell(x)$ multiplied by $\exp(z(y-x))$: the factors multiply
correctly since $\sum y_i=n$ and $s\le n$ is automatic on these
rows. By monotonicity of the positive $g_\ell$, for $x<y$,
\[
 |g_\ell(y)-e^{z(y-x)}g_\ell(x)|
 \le q^{y-x}g_\ell(x)-g_\ell(y),\qquad q=2000/1999.
\]
Here use $|e^v-1|\le e^{|v|}-1$ and $e^{1/2000}<q$. Omit $a_y\le1$.
The resulting coordinate bound $D_y$ is the weighted prefix mean
of the right side, $D_0=0$. Upon squaring one may ignore the sum-$n$
restriction, giving norm at most $(h\sum D_y^2)^{k/2}$. Apply
Cauchy's derivative bound at zero, multiplying this norm by
$\sum_j |[u^j]p_\ell|\,j!\,2^j$ to recover the polynomial.
The code checks each such bound against $10^{-15}\sqrt I$.

By (4), (5), the triangle inequality, and
$.0021096^2<.0000044507$, half the relative projected norm squared
exceeds $.00000222$. No optimization over the gates or over the other
output degrees was used.

## 4. Verification and resulting open test

Run **py -3 -B -u erase_null.py** (SHA256 681349B2…); this calls
the exact packed Decimal multiplication of max_profile.py, not an FFT.
All arrays of products of two coordinate factors are normalized by
500; their total mass is checked at most one. A downward rounding by
one unit in a nonnegative input array or after a convolution costs
at most $n+1$ units in $\ell^1$; multiply the loss by the number of
leaves or internal nodes of the full product. The factor $110(n+1)$
is conservative. Upper and lower approximations for $a_j^2$ are
formed *before* doing this, by the monotone prefix recurrence, and
the two signs are compared to their respective products. The same
normalization divides $I$ by $(500h)^k$, so cancels. The prefix
recurrence for $D_y$ rounds the numerator up and denominator down.
Actual replay gave a lower jump price 4450746 in units $10^{-12}$,
two upper squared residuals 1144395 and 665063 in units $10^{-18}$,
and credit at least 2220778 in units $10^{-12}$.

Consequently the candidate implication in max-kernel (2) improves to
\[
    \boxed{\liminf_w\limsup_X\sum_e\mathcal D_{3,e}>-.00019273
                    \quad\Longrightarrow\quad H_1\le168 .}                 \tag{6}
\]
Indeed $.000383249648259+.00000222>2(.00019273)$.
All previous numerator estimates use the *unchanged* prime terms;
their normalization $M I$ still refers to the old uncut root.
This is a denominator credit, not a new estimate on three prime
factors and not a numerical verification of the hypothesis in (6).


## 5. Extra credit from the rim, with an explicit correction

A nonauthor checked §§1–4 above (F754F49F) and independently replayed
erase_null.py. The following sharpened choice uses that reviewer's
suggestion. Let $T$ here denote the output rows of $L^{\otimes k}$ at
$\sum y_i=n$, not the companion radius. Use density $h^k$ for all
norms in this paragraph. Set
\[
 b=-T^* T J,\qquad c=13/20.
\]
Since $T$ only sees $s\le n$, (4) gives $\|T\|\le1$ on the full
space and $b\in\mathcal K$. Use **$c b$ instead of $P U/2$** in (2),
not both. With $j=\|T J\|^2/I$, (5) gives
\[
 \langle U,b\rangle/I\ge j-(.0000021+2\cdot10^{-15})\sqrt j
                    >(1-.00101)j,\qquad \|b\|^2/I\le j.
\]
Crucially the failure $\Delta$ is zero on the entire rim $s=n$,
where the old root was already zero. Writing $b_n=1_{s=n}b$,
complete the square on the strict interior:
\[
 \|U-\Delta-cb\|^2\le
 I-2c\langle U,b\rangle+c^2(2\|b\|^2-\|b_n\|^2)+o_w(1).
\]
The same passage from independent labels to the counting norm as
in §1 is understood. On the rim, $b_n(y)=-J(y)\prod_i a_{y_i}^2$:
the ordered input and output have equal total degree so must coincide.
Consequently $\|b_n\|^2/I>.000002041$ by the first convolution of §3
with $a_y^4$ in place of $a_y^2$. Run
**py -3 -B -u erase_rim.py** (1B64940F…) after the previous check.
The resulting credit is at least
\[
 2c(1-c-.00101)(.0000044507)+c^2(.000002041)
                      >.0000028815.
\]
Thus **the best open test here replaces $-.00019273$ in (6) by
$-.00019306$**, using this one new root. This is still only a
conditional implication. It does not add two credits for the same
jump or use cancellation between the three true prime variables.
