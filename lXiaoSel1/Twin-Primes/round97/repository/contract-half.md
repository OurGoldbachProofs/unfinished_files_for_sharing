# R97r-AA · q 展开后，双低标的一条真正过半级模段

**结果。** 用 [R97r-Z](contract-marks.md) 原复 \(z,P_Y,C_X(t)\)，固定一个 \(h=\pm2\)，原采样 \(X<n\le2X\)；以下不拆不同余商阶 j、不换真素、不使用 B55–56 的高导子范数。把 \(z^{\Omega(m)}\) 完整展开后，在一个 LD59 过半倍长段，所有 \(P^-(q)>X^{.1-2\Delta}\) 的**合并模** \(q\)（含粗合模）真有号误差 \(\ll\Delta^2 H\)。例如 \((\sqrt X,2\sqrt X]\) 的 \(P^-(q)>X^{.1}\) 子段是 \(o(H)\)。这只是原展开的一块，不是整个低标剩余，不更改 .67996531。

## 0. 先收 R97r-Z 的审口

非作者 lead、lit 已分别对 Hughes [v1 Theorem 12 第二式与 §2](https://arxiv.org/pdf/2612.15815v1#page=5) 及 [作者源码 JointStdBody 65–80](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/28ea3aa5158a55520946b1fee0b41584eee14483/src/JointThmCof.lean#L65-L80) 纸核。标准起点下的第二不等式只要求 \(s\) 正整数且 \(1\le s\le\lfloor2X\rfloor+|h|\)（更外无项）；不限制短商或另加粗度。对每个精度 \(A'\) 先给 B/K，再对固定 \(\nu=-h\ne0\)、\(T,\xi,w\) 一致估计，常数可依 \(\nu\)；K 在原稿取定的 \(c,\vartheta,\kappa\) 及精度后固定。真正允许是 **每个 s 内对选定带积 a 合并、再对 s 取绝对**，且 \(\xi(a)=\prod_{p\mid a}\xi(p),\,|\xi(p)|\le1\)。两向各跑，绝不从一方反射得到另一方。原 \(Y=e^{\sqrt L}\) 在 \(L^B\le Y\le e^{L^{1-\kappa}}\)。

独立核查 \(\tau\) 截尾：两种函数 \(\Gamma(s)\) 至多 \(\tau(s)\)，只截这条共同 s。截外逼 \(\tau(n)>L^D\) 因 \(s\mid n=as\)。固定 n、T，先 a 的选择至多 \(\tau(n)\)，再 t 或 d 的拆分也至多 \(\tau(n)\)；不是对每个 t 另交一次 \(XL^{-A'}\)。\(|\Lambda(n+h)-\Lambda_Y(n+h)|\ll L\)，故在每个 T
\[
 L\sum_{\substack{X<n\le2X\\\tau(n)>L^D}}\tau(n)^2
 \le L^{1-D}\sum_{n\le2X}\tau(n)^3 \ll XL^{8-D}.
\]
带数 \(O(\log L)\)，其 K 元组数 \(O((\log L)^K)=o(L)\)，对固定精度仍任意 log 省；先取 \(D>A+12,A'=A+D+4\)，再取 \(K(A')\)，无量词环。原 lcm Fourier 三分配与 \(|3z|<1\) 亦有 lead 非作者纸核。R97r-Z (2) 对 **m 高标** 可任意择 t,j 相位，(3) 的 **t 高标、m 低标** 只能任意择 j 相位（一般逐 t 相位破坏对 a 的乘性）。对全 R97q、全低标或式 (3) 没有逐模 TV 声称。固定 .212 是另案；门 .67996531 只属原移动半径。

## 1. 严格保留原权的合并模

以 \(B(u)=1_{\varpi(u)<K}\)、\(E(y)=P(y)-P_Y(y)\) 记 R97r-Z 去掉两块后的真余项：
\[
 \mathcal R=\sum_{X<tm\le2X} B(t)B(m)\,C_X(t)\,z^{\Omega(m)}E(tm+h),\qquad
 D_X=-\frac{\Im\mathcal R}{H\Im z}+o(1).
 \tag{1}
\]
这里 \(K\) 用 §0 的共同精度选一次；以下同样的 s 截尾代价不更大，不重新选择一套带。令 \(h_z=\mu*z^\Omega\)，则 \(h_z(p^j)=(z-1)z^{j-1}\)，\(z^{\Omega(m)}=\sum_{d\mid m}h_z(d)\)，不要求各因子互素。置 \(q=td,\ m=dk\)，\(\mathcal R\) 恰为
\[
  \sum_q\ \sum_{t\mid q} C_X(t)h_z(q/t)B(t)
       \sum_{X<qk\le2X} B((q/t)k)E(qk+h).
 \tag{2}
\]
\(C_X(t)\) 的原截点 \(t\le X^{1/2}e^{-2(\log L)^2}\) 仍由系数自动实现（或固定半径 .212 的另案），没有截 d 或强认各项互斥。现在只选一个 [LD58 §1](../long-divisors/gap-power.md) 所定义的模段
\(\mathcal I=(Q,Q']\)，\(\sqrt X\le Q<Q'\le\min(2Q,X^{.5+\Delta})\)，\(\Delta\) 先固定并满足 [LD59](../long-divisors/rough-moduli.md) 的全部约束；从中任取
\[
          \mathcal Q\subseteq\{q\in\mathcal I:P^-(q)>X^{.1-2\Delta}\}.
\]
所有带素 \(\le e^{L^{1/4}}\)。所以 \(t,q/t\mid q\) 都是无标的，**两条**原低标指示恰化成 \(B(k)\)，不是把未观测到的粗性松掉。因而 (2) 中这块确为
\[
 \mathcal R_{\mathcal Q}
   =\sum_{q\in\mathcal Q} A_X(q)
        \sum_{\substack{X<qk\le2X\\\varpi(k)<K}} E(qk+h),\qquad
 A_X(q)=\sum_{t\mid q} C_X(t)h_z(q/t).
 \tag{3}
\]
仍保留全部原 t 项和原符号。同一 n 也可能因别的 q 进入 (2) 的别项，不可从原真样本删掉 n。

令 \(r=|z|=2/\sqrt{45}\)，\(|z-1|=4r\)，\(|C_X(t)|\le1_{\mu^2(t)=1}(3r)^{\omega(t)}\)。局部对 \(p^e\parallel q\)：\(e=1\) 的两项合价 \(3r+4r=7r\)，\(e\ge2\) 的合价 \(4r^e+12r^e=16r^e\le(7r)^e\)。又 \(\Omega(q)\le5\)，因为 \((.5+\Delta)/(.1-2\Delta)<6\)。故
\[
                         |A_X(q)|\le (7r)^5<40.
 \tag{4}
\]
这允许粗合数及重复素。例如 \(\log_X p\simeq .2000,\ \log_X p'\simeq .3000+\lambda\) 的 \(q=pp'\) 在允许尺度时有非平凡 \(t=p\) 项。若限 \(q\) 为素且 \(q>\sqrt X\)，唯一 t 是 1，正好 \(A_X(q)=z-1\)，不是另加一层收益。

## 2. 从自由商支付低标：同一 \(E=P-P_Y\)

**真腿无标记限制。** 在 LD59 (1) 置全部 \(u_p=0\)（\(U(1)=1\)），所选 \(\mathcal Q\) 恰在 \(A(q)=1\) 的支。于是由其绝对和
\[
 \limsup_X\frac{L^2}{X}\sum_{q\in\mathcal Q}
  \left|\sum_{X<qk\le2X}P(qk+h)-\frac{\pi_X}{\phi(q)}\right|
 \le D_*\Delta^2+O(\Delta^3).
 \tag{5}
\]
\(\pi_X=\pi(2X)-\pi(X)\)。把书面的 \(X<qk+h\le2X\) 改为 \(X<qk\le2X\) 只影响 \(O_h(1)\) 个整数 \(qk\)，总发生 \(\sum O(\tau(qk))=X^{o(1)}\) 次，故在 (5) 无损。这里还完全**没有**对 k 的分布读数。

**原模型的同一自由商。** 对 \(q\in\mathcal Q\) 和所有 \(p\le Y\) 都有 \(p\nmid q\)。对 k 的模型筛直接用 [R97q §2](../lead/contract.md) 的偶奇 Bonferroni，阶 \(J=2\lceil(\log L)^2\rceil\) 与 \(J-1\)。任一出现的 \(e\) 方自由且 \(e\le Y^J=X^{o(1)}\)，CRT 给 \(qk+h\equiv0\bmod e\) 的唯一余类（包括 2）。共同平滑因子 \(1/\log(qk+h)\) 分部后，主项是
\[
  \frac{\prod_{p\le Y}(1-1/p)}{q\,\prod_{p\le Y}(1-1/p)}
           \int_X^{2X}\frac{dv}{\log(v+h)}
\]
即全筛乘积抵消。Bonferroni 的相对余用 \((\sum_{p\le Y}1/p)^{J-1}/(J-1)!\) 及 \(1/\prod(1-1/p)\) 付任意 log 节省，端点舍入总代价 \(\#\mathcal Q\,Y^J L^{O(1)}=X^{.5+\Delta+o(1)}\)。\(\sum_{\mathcal Q}1/q=O(1)\)，PNT 换 \(\pi_X\) 无损；\(q/\phi(q)=1+O(1/X^{.1-2\Delta})\) 由 (4) 用过的 \(\Omega(q)\le5\)，同样幂小。于是
\[
 \sum_{q\in\mathcal Q}
   \left|\sum_{X<qk\le2X}P_Y(qk+h)-\frac{\pi_X}{\phi(q)}\right|
                      \ll_A XL^{-A}\quad(\forall A>0).
 \tag{6}
\]

**从同一自由商减真高标。** 没有把 (5) 的绝对值塞进一个新的 k 切片。对高标差异
\(\sum_{\varpi(k)\ge K}E(qk+h)\) 用任意 \(|\eta(q)|\le1\) 对偶。照 [R97r-Z (2)](contract-marks.md) 的实核：选 k 命中的最先 K 带 T，写 \(k=av,\ s=qv\)；Hughes 的 \(\xi(p)=p^{-\sigma}\)（用 \(\int_0^1 n^{-\sigma}\,d\sigma\) 按原 log 归一），伴随
\(\Gamma(s)=s^{-\sigma}\sum_{q\mid s,\ q\in\mathcal Q}\eta(q)\rho_T(s/q)\)。
其 \(|\Gamma|\le\tau(s)\)，与 §0 同价，带平方仍可舍，\(E\) 和真 dyad 仍与前两式相同。故
\[
 \sum_{q\in\mathcal Q}
    \left|\sum_{\substack{X<qk\le2X\\\varpi(k)\ge K}}E(qk+h)\right|
            \ll_A XL^{-A}
 \tag{7}
\]
对本次共同选择的 K 和所请求固定精度。用 (5)–(7) 相减再取模，每 q 的低标差得到同一总价。代回 (3),(4)，实际归一为
\[
 \limsup_X
 \frac{|\Im\mathcal R_{\mathcal Q}|}{H|\Im z|}
  \le \frac{(7r)^5}{\mathfrak S_2|\Im z|}\big(D_*\Delta^2+O(\Delta^3)\big).
 \tag{8}
\]
对于固定子族 \(q\in(\sqrt X,2\sqrt X],\,P^-(q)>X^{.1}\)，它对每个固定 \(\Delta>0\) 均包含在 (8)，可先 X 再 \(\Delta\downarrow0\)，不偷换被支付的粗模集，得 \(o(1)\)。若限素模，系数上界可用 \(|z-1|\) 替代 (4)。

## 3. 本法的第一断点

- 固定宽 \((\sqrt X,X^{.5+\Delta}]\) 有 \(O(1+\Delta L)\) 个倍长段，(5) 的绝对价只导出原尺度 \(O((\Delta^2+\Delta^3L)H)\)。同系数没有替每段自动收一个 \(1/L\)；尤其真素 \(q>\sqrt X\) 的系数 \(z-1\) 是固定非零常数。不能从 (8) 推全宽 \(O(\Delta^2 H)\)，也不能把静态 \(\Delta\) 定理未经速率升级直接代 \(\Delta=L^{-b}\)。
- 即使只在一段，对命中带素的 q，(2) 的 \(B((q/t)k)\) 可能随分拆 t 变。这一轮只对粗 q 付清；不声称由 LD59 得到任意模或任意余商 \(\Omega(k)\) 的 TV。若再固定 \(\Omega(m)=j\)、或额外筛 \(k\) 的粗界，(5) 的无权自由商起点就不再匹配，(7) 只保证高标不是精确 rank。
- \(q\) 不靠半级的长块（包括原 \(t=1,d=n\) 时 \(k=1\) 的真素端）仍在，不能挪 (8) 到这些远项。没有支付整块 R97r-Z 的双低标残差或得到 twin 下界。

仅源论文/已核本地 LD59 与 R97r-Z 作输入、纸面代入；不运行 Lean、不收费新的频率。
