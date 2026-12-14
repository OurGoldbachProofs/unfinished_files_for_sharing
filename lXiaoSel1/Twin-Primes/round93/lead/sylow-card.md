# R93b · A finite stress test of both branches

[Code](sylow93.py) (SHA-256 prefix 3DB29C39). Run py -3 -B sylow93.py. Only integer arithmetic is used. These are **examples**, not a replacement for the geometric test of [sylow.md](sylow.md).

Take the two common twists \(e_p(-(x+y)^4/12),e_p(-(x-y)^4/12)\). With \(p>3\), they turn the phase \(x^2y^2\) into a sum of pure x and y terms. For \(x^3y\) they leave \(x^3y-x^2y^2\) modulo pure terms. For these last two choices respectively, the normalized matrix \(M_{xy}=p^{-1/2}e_p(\text{phase with twists})\) on the full affine plane satisfies
\[
 \operatorname{tr}(MM^*)^2=
 \begin{cases}
 p^2 & (x^2y^2),\\
 p+(p-1)^2/p &(x^3y).
 \end{cases}
\]
Indeed in the second case a Gram entry is a normalized quadratic sum in y for \(x'\ne\pm x\), vanishes for \(x'=-x\ne0\), and equals one on the diagonal. In the first case the matrix has rank one and norm \(\sqrt p\). This trace check alone does **not** give a constant operator bound in the second case.

The script counts ordered pair differences in every pair of rows, checks all nonzero residue frequencies in the resulting four-step histogram have equal count, then subtracts one of these counts from the zero count. This yields the exact cyclotomic trace multiplied by \(p^2\), with no tolerance or eigenvalue rounding. In addition, it checks the following finite restrictions of (4) in the paper:

* For every triple of nonzero increments along \(x,x+y,x-y\), at \(y=1\) it tests the step from x=0 to 1 in the difference cube: zero versus \(-6ijk\).
* For every pair of nonzero additive increments along \(x,x+y\), and every allowed x at \(y=1\), it compares \(1/(x+y)\) against \(x/(x+y)\). The former cube vanishes; the latter has more than one value.
* On the torus it uses all pairs of ratios \(\ne1\) along \(x,x/y\), comparing \((x+y)/(x-y)\) against \(x/(x-y)^2\). The former cube vanishes; the latter again varies.

At p=29 the three numbers of increment tuples are 21952, 784 and 729. The raw four-step counts are 47125 (mixed after twisting) and 707281 (rank one). The six-prime result digest is 957ca5a209595d834f25128dca3495580ea9312ba4e2ea2301599c4cc44753f5. No integer prime-correlation credit.
