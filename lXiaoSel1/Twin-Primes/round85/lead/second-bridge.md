# R85e · Second bridge inside the same empty third-mark corner

This **replaces**, and is not added to, the whole of [R85c §3](corner.md). All guards (1), symbols and transfers are unchanged. Besides the original offer \(D\le\min(\theta(t),1-2p)\) we may use
\[
       p+t+2r<D\le
       \min\left(\theta(t),1-p-q,\frac{5-3(p-q)}8\right).        \tag{4}
\]
As before \(t=q+r,\ d=D-p-t<p\). Choose D **before** comparing terms on different input axes u. We change the assignment proof only.

For \(u\le d\) or \(u\ge p\) retain the outer placement \((u,t,D-t-u)\) of R85c. In \(d<u<p\), put \(v=1-D-p\):

* When \(u\le v\), use \((u,D-p-u,p)\), placing r,q in the first two slots exactly as in R85c. Its tests follow from \(D+u+p\le1\) and \(u+p\ge d+p=D-t\ge (5D-2)/3\).
* When \(u>v\), use \((u,D-q-u,q)\), placing r,p in the first two slots. Again \(u>d>2r\), and \(D-q-u>D-q-p>.2>p\). Now
\[
 D+u+q\le D+p+q\le1,\qquad
 u+q>1-D-p+q\ge(5D-2)/3
\]
by (4), so the other test \(5D-3(u+q)\le2\) holds too.

The two remaining slot capacities together still leave d for the square-prefix list. Enlarge the bridge as in R85c to \(d-100\sigma<u<p+100\sigma\); in its first part the two excesses are at most \(0,300\sigma\); in the second at most \(100\sigma,0\). Use precisely the old reductions by \(\sigma,500\sigma\) in the first two slots, the old outer reductions and common actual suffix \(d-600\sigma\). Use compact interior subdivisions or an additional \(o(\sigma)\) tolerance at cut points. In particular q now in slot 3 is a genuine prime modulus factor, and no modulus coefficient is chosen as a function of a specific input integer.

For example \(p=.198,\ t=.259,\ r=.074,\ q=.185\) pass (1); \(D=.6115\) gives \(d=.1545>2r\), while \(1-2p=.604<p+t+2r=.605\). This portion was not paid by the first bridge.

Use \(p_0,t_0,P_1,T,l\) of R85c §3. Obtain the common new lower residual by replacing the old d there with the **maximum** of that d and
\[
 d_1=\min\left\{\min((1+t_0)/2,1-1.5T)-P_1-T,\
          1-2P_1-2T+l/2,\ (10-22P_1-10T)/19\right\}.
\]
Indeed for \(l/2<r<d_1/2\), \(D=p+t+d_1\) satisfies the middle condition in (4) using the lower r; its last condition amounts to \(8d_1\le5-11p-5t-3r\), secured by the upper r. The rounding in [second-bridge.py](second-bridge.py) takes each new upper endpoint down to units of \(1/(14R)\). For each \(p,t\) cell take a single proposal and a single r integral, exactly as in the previous calculation.

| R | retained cells | total numerator in units of \(10^{-18}\) |
|---:|---:|---:|
| 3000 | 4955 | 851498624851999 |
| 60000 | 2143444 | 1011851410971509 |

Keep only \(.001011851410971\) from the second grid. The new price from [R85b](upper.md) is \(K'-.001011851410971<3.24065186388\). Repeating **all** comparisons in R85b §3 through [jointbridge.py](jointbridge.py) gives triple-discount numerators \(1328811449229,867571552244\), and upper bounds \(.21066227547,.51961470783,.90214926699,.31512684463\) on S,V,D (as in R84c) and Z. Hence
\[
 \boxed{.87225053938<\liminf W\le\limsup W<2.19809991345,\quad
        \liminf(R_{f'}+1.5B)>.71468711706.}
\]
In the uncentered units this last inequality gives
\(\liminf([f',P]_h+1.5B)>.50205162719\) by the exact same mass \(m_{f'}\). The **unproved sufficient** centered condition \(\liminf R_{f'}\le.71468\) would imply \(\limsup B>.00000474\); a raw upper bound \(\liminf[f',P]_h\le.50175\) would imply \(\limsup B>.00020108\). No upper estimate at either target is supplied. Both orientations are separate, and W still refers to the R84c combination.

Replay *py -3 -B round85/lead/second-bridge.py*, then *py -3 -B round85/lead/jointbridge.py*. No repeated pricing of old gains and no claim of a power saving.
