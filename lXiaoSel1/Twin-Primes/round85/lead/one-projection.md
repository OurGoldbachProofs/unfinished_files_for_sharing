# R85d · A single norm-one upper projection, with a necessary warning

Use [R85a](phases.md)'s bands, \(s=\Omega_A+\Omega_M,\ b=\Omega_J,\ k=\Omega_D\). Let \(\zeta=e^{i\pi/6}\). On primes define a completely multiplicative unit phase v by
\[
 v(p)=
 \begin{cases}
  \zeta &\log_Xp\in A\cup M,\\
  \zeta^3 &.46<\log_Xp\le .85,\\
  1 &\text{otherwise.}
 \end{cases}
\]
Set \(U=-\Re\{Y_{.161}\mu^2 1_{b=0}v\}\). Then
\[
                 f'\le U
\]
pointwise on the dyad, with equality on all prime and semiprime inputs. The high cut is important: this is **not** an angle depending only on s. For the proof, off the mask both sides vanish. A composite surviving the mask cannot have a prime factor \(>X^{.85}\), because \(.85+.161>1\). A prime in the dyad has phase 1. In the remaining cases the argument of v, in units of \(\pi/6\), is \(s+3k\). The complete possibilities and real values are
\[
 \begin{array}{c|c|c}
 \Omega&(s,k)& U\\\hline
 2&(0,2),(1,1)&1,\ 1/2\\
 3&(2,1),(3,0)&\sqrt3/2,\ 0\\
 4&(3,1),(4,0)&1,\ 1/2\\
 5&(5,0)&\sqrt3/2\\
 6&(6,0)&1
 \end{array}
\]
since two low factors do not fill the dyad and neither \(2(.46)+.161\) nor \(.46+4(.161)\) is at most 1. Dropping \(\mu^2\) makes the masked phase completely multiplicative; on all squareful inputs U can only increase from zero, so the inequality still holds. Equality need not then hold at squareful inputs.

For each orientation [R85c](corner.md) would give \(\limsup B>.00018458\) **if** \(\liminf [U,P]_h\le .50175\). This is a raw one-sided condition, not a centered discrepancy statement: the model main term for U need not equal \(m_{f'}\). Indeed the function has a deliberately chosen distinction between primes and composites on the rough dyad, and the model pays for nonnegative extra higher-factor layers. Thus one should not infer a simpler analytic estimate from the coefficient norm or the number of projections. The centered test and all numerical upper estimates in R85b/c remain unchanged.
