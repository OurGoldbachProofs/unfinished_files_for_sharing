# C　用非负的合数行提高同一配对指标的无条件下界

沿用 [有号行推导](C-sign-row.zh.md) 和 [三次权稿](C-complete-cubic.zh.md) 的 \(C,T,L,R,s,p,r,\mathcal S,\mathcal J,G\)。本稿只需要原有二次权。对每个充分大偶数，在固定截断 \(2^{-44}\) 的同一指标上有
\[
 \boxed{\displaystyle D_{23,N}>7.52324>.76907\,s^2.}
\]
该无条件下界仍低于三次权稿要求的 \(.9946s^2\)。

取任意趋于无穷的偶数序列的一个共同子列极限。记
\[
 j=\mathcal J(R,R),\qquad k=\mathcal J(R,L),\qquad l=\mathcal J(L,L),
 \qquad E=2\mathcal S(T)+\mathcal J(T,T).
\]
逐行使用 \(F_2=C+L-R\) 的合数部分，得到
\[
 \mathcal S(R)+\mathcal J(R,C)+k-j=4r .
\]
因 \(C,R\ge0\)，故 \(\mathcal S(R)+k\le4r+j\)。于是
\[
 E=2\mathcal S(L)-2\mathcal S(R)+j+l-2k\ge-8r-j+l .
\]
另一边，\(\mathcal S(R)\le4r\)，且 [第三标记稿](C-complete-richert-three.zh.md) 已证 \(j+2k+l=\mathcal J(|T|,|T|)<.41735\)，所以
\[
 E\ge-8r+2j+2l-.41735 .
\]
将第一式取两倍再加第二式，抵消 \(j\) 后用 \(l\ge0\)，得
\[
 E\ge -8r-.41735/3 .
\]
因此由半径恒等式及 \(r=p+s-3\) 得
\[
 \mathcal J(C,C)=s^2-(4-s)^2+G+E
  \ge 8-8p-.41735/3+G .
\]
这里 \(p<.04216\)，\(G\ge0\)。由 [固定截断稿](C-positive-finite.zh.md) 的反向误差，\(\liminf D_{23,N}\ge \mathcal J(C,C)-.00036\) 在该子列成立。数值上
\[
 8-.33728-.41735/3-.00036
 =7.52324333\ldots>7.52324>.76907(3.12765466)^2 .
\]
若有无穷多偶数违反开头的不等式，沿它们抽取共同子列即矛盾。这个下界在 \(G=0\) 的假设下也成立，本身不排除没有双素数表示的偶数。
