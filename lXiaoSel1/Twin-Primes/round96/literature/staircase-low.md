# R96-L3b · Additional low-V fronts only

Take the normalization of [staircase](staircase.md) (1) including its nonnegative baseline tail. Exactly the same columns M / Li-v2-I / Li-v2-II, with the same upstream status, give the following **upper values of \(10^{12}E\)**:

|V|M|I|II|
|--:|--:|--:|--:|
|40|61981787542|53393372463|34383883315|
|45|46013768934|38924551637|23493684178|

Use the same parameter ladders but raise the plateau in g from 1.23 to 1.26 since \(.562/(.249-.025)<2.52\); \(\lambda_i>a\) still throughout. There is one further change: at \(V=40\) the M terminal has \(D_k=.952<1\). Instead of \(J(D_k)\) in the reference alone, use with \(b=1-D_k\)
\[
 \int_0^\infty t^2 g(t+D_k)dt
 \le J(1)+2b(.782)+b^2+.42b^3.
\]
Indeed \(s=t+D_k\ge1\) contributes \(J(1)+2b(e^\gamma-1)+b^2\) by \(g=-\rho'\) there. Below 1 integrate the plateau upper bound \(1.26\). The Q terms are unchanged in form including for \(D<1\). [staircase_low.py](staircase_low.py) reproduces the costs with the same directed grid and checks \(e^\gamma<1.782\) via \(H_{10000}-4\log10\). Only the last entries of the three ladders are required as terminals. No claim on the independent high-layer tail.
