# R111 · Du 领圈整移：第一个缺失的整数输入

**单工具审计：移植未闭合，首断在双边逆元角区，先于粗层解耦。** 只读 [Du 中稿](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main_zh.tex#L138-L166) 固定提交 e1ea58c8ea399930b83ffe621da50eb170a8d50d（该文件 blob 1a128946a52f2621f4b006543b9ecf609850da5d）、[L44](../literature/du-collar.md) AA9A1360。未复审特征二证明，不把函数域结论当整数定理。

## 精确落点

固定 \(h=\pm2\) 之一，\(n'=n+h\)，保留 Du 的互素掩码 \(J(n)=1_{n\ \mathrm{odd}}\)，记 \(\langle A\rangle=H^{-1}\sum_{X<n\le2X}J(n)A(n)\)，**没有** \(P(n+h)\)。用 L44 的精确底数 \(\log_n d,\ \log_{n'}e\)，令 \(\ell(n)=\Lambda(n)/\log n,\ M=M_\delta,\ \Gamma=\Gamma_\delta,\ \mathcal H=\mathcal H_\delta,\ A=M+\mathcal H\)。撇号表示在 \(n'\) 取值。反射确给 \(\ell=A-\Gamma\)，所以逐项恒等
\[
 \ell\ell'=\Gamma\Gamma'+M\ell'+\ell M'-MM'
       +\mathcal H\ell'+\ell\mathcal H'
       -(M\mathcal H'+\mathcal H M'+\mathcal H\mathcal H').
\]
幂素数和固定平移的端点变化均为 \(o(H)\)。两项 \(M\ell',\ell M'\) 由 L44 §1 对应的短模 BV 各给归一主项 1。这里 \(MM'\) 也给 1：固定 h 的奇轴只保留奇且互素的 d,e，\(de\ll X^{1-2\delta}\)，单个模 \(2de\) 的端点误差 \(O_\delta(1)\) 可总付；变底权用分部求和。其双 Euler 模型除掉两份 \(1/\zeta\) 后在零点为 \(4\prod_{p>2}(1-(p-1)^{-2})=2\mathfrak S\)，奇轴乘 \(1/2\)，两端斜率各为 \(-1\)，给 \(H(1+o(1))\)。这些主项不需过半模或角区。

因此对忠实的整数紧箱 \(K_\delta(X)=\langle\Gamma\Gamma'\rangle\)，
\[
 B_X-1-K_\delta(X)
 =\langle\mathcal H\ell'+\ell\mathcal H'\rangle
 -\mathcal R_\delta(X)+o_\delta(1),\qquad
 \mathcal R_\delta=\langle A A'-MM'\rangle .
\]
首项是真素轴各一边，L44 (1) 已给 \(O(\delta^{\delta_F}/\sqrt{\log(1/\delta)})\) 的上极限；同端加 \(R_f(n)^2\) 的 \(O_f(\delta^2)\) **不是** 双边乘积结论。完整归约还缺一个具体整数估计：
\[
 \boxed{\lim_{\delta\downarrow0}\limsup_{X\to\infty}
         |\mathcal R_\delta(X)|=0.}
\]
有此才可把收缩后的 \(\Gamma\times\Gamma'\) 当作唯一剩余符号箱；压低箱子本身仍是另一步。原输入所写的无奇轴掩码版本和固定 \(\log_X\) 版本也不能默认为同一个精确恒等式。

## 首个缺失范围、为何 BV 不付

把 \(\mathcal R_\delta\) 展开，系数是 \(\mu(d)\mu(e)\) 乘
\(w(u)h_\delta(v)+h_\delta(u)w(v)+h_\delta(u)h_\delta(v)\)，其中 \(u=\log_n d,\ v=\log_{n'}e\)。其 CRT 密度 \(1/(2de)\) 理想主项是 \(o(H)\)（同一双 Euler 分解，至少一端在原点平坦）。在 \(de\le X/(\log X)^B\) 的进度误差也可逐对支付：每对 \(O_\delta(1)\)，至多 \(O(X(\log X)^{1-B})\) 对，\(B>3\) 足够。**第一个未购入的是剩余角区的有号 CRT 误差总和**：\(M\mathcal H'\) 允许 \(de\gg X\)、直至 \(O(X^{1+\delta})\)；\(\mathcal H\mathcal H'\) 直至 \(O(X^{1+4\delta})\)。写 \(n=dm\) 后要数 \(m\equiv-h\bar d\bmod e\) 的短段，长度 \(\asymp X/d\) 可小于 e；仍是合法 CRT 类，但不能按密度精确计数。要在 \(\mu(d)\mu(e)\) 及冻结权下证出 \(o_\delta(H)\)，或能随固定 \(\delta\downarrow0\) 消失的相对误差。通常素数 BV（含本轮有真长素轴的矩形桥）没有这样的双前向 Möbius 逆元输入，更不能用 L44 的非负平方替换右侧反射因子。问题不是“整数没有 Kloosterman 界”，而是缺合乎该双边短段与权的平均估计。

这正对应 [Du 的 prop:crt-corner](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main_zh.tex#L385-L436) 和 [外层用处 L724–734](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main_zh.tex#L724-L734)。原稿后续 [\(H_\delta\Gamma_g\) 粗层解耦 L892–937](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main_zh.tex#L892-L937) 用每模、每个素度数的非主角色平方根界，包括素度数小于模度数；也不能用单真素轴 L44 代替，但不是移植的首断。上述整数恒等式改用 L44 已付的单真素项，将要求精确缩到一个**双边带号差**，无需先声称已把原稿所有绝对解耦照搬。
