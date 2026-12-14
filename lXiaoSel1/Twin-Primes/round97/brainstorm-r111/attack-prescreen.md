# R111 · 真 \(pqu+h=rs\) 一次净值预筛

**INCUBATION／不入账。** 只检查一个事前固定的正宽盒，未估计真五素迹。先 \(h=+2\)，\(h=-2\) 单独复制同一记账（不拼样本）。原 \(H,W,T_t\) 和全部父项不变。

取 \(\mathcal B=\{.210<x_p<.220,\ .230<x_q<.240,\ .300<b_r<.350\}\)，\(b_r=\log r/\log m,\ m=n+h=rs,\ r<s\) 真素。记 \(L_{\mathcal B,X}\) 为 [attack §4](attack.md) 中的 \(\mathcal L_{2,X}\) 在该盒的限制，即仍对真 \(p,q,u,r,s\)、\(pqu+h=rs\)、\(X<pqu\le2X\) 加 \(2b_rW/H\)，不乘新权。\(J_{\mathcal B,X}\) 是同一右半素盒内的原 \(J_{2,X}\)。旧式 (8) 的分盒版给
\[
 J_{\mathcal B,X}=A_{\mathcal B}-L_{\mathcal B,X}+o(1),\qquad
 A_{\mathcal B}=\int_{.210}^{.220}\int_{.230}^{.240}
 \frac{W(x,y)}{xy(1-x-y)}\,dy\,dx
 \int_{.300}^{.350}\frac{2\,db}{1-b}.
\]
**旧付的是 \(A_{\mathcal B}\)，不是 \(L_{\mathcal B,X}\)。** 对完整 \(T_t\) 展开 \(e\)，\(pqe\le X^{.4601}\)，能唯一拆回标签并用旧积序列大筛（右端 \(r,s\) 均在固定正幂盒，\(s\) 为独立真素列）。恢复 \(P(u)\) 时系数含 \(P((rs-h)/(pq))\)，该独立性立即丢失。此盒不是零宽、同标碰撞或近半级边际：由旧 \(x/.48\le G(x)\le1\) 及 \(0\le W\le4\)，有 \(25/135168\le A_{\mathcal B}\le400/169533\)，即约 \([.00018495,.00235943]\)。

**理想付款也不省父账。** 定 \(J_{\rm rest,X}\) 为反投总和减去本盒 \(J_{\mathcal B,X}\)，保留所有相余真项与符号。旧恒等式和 \([V_3^T]\ge0\) 给
\[
 [V_3^T]=I+A_{\mathcal B}-L_{\mathcal B,X}+J_{\rm rest,X}+o(1),
 \qquad
 J_{\rm rest,X}\ge -I-A_{\mathcal B}+L_{\mathcal B,X}+o(1).
\]
所以从旧账**独立于 \(L_{\mathcal B,X}\)** 可用的下价只是 \(-I-A_{\mathcal B}\)（用 \(L_{\mathcal B,X}\ge0\)）。连比匹配模型更乐观的理想付款 \(L_{\mathcal B,X}=o(1)\) 都仅使两边的 \(A_{\mathcal B}\) 精确抵消，仍只得 \(\liminf[V_3^T]\ge0\)。若理想付款指 \(L_{\mathcal B,X}=A_{\mathcal B}+o(1)\)，则旧账仍只给 \(J_{\rm rest,X}\ge-I+o(1)\)。这是同一组记账不等式的饱和检查，**非**整数反例，也不声称满足其他未调用的矩。

因此父证书中 \(+.175[V_3]\) 没有新的可扣下价；保留现有 \(M\) 包络。即使给本盒最优上价，仍缺不回用 \([V_3^T]\ge0\) 的、对整个余项严格超过 \(-I-A_{\mathcal B}\) 的下价；不能把该盒的已知 \(A_{\mathcal B}\) 另作退款。这一接法封存孵化，不开第二盒，不动外部文件。
