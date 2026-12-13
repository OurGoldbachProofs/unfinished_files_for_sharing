# R82 · 附件 §3 复核：去掉互素前提，并把未锁外沿压到平方宽度

**结论。** 联合上筛的模预算够用。原稿第 43 行要求 \((U,N)=1\)，第 58 行插回时未锁并不能推出这个条件；可以修复，不必改题。利用互补侧还必须有一枚大素，原稿的 \(\delta(1+\log(1/\delta))\) 可改为 \(O_\lambda(\delta^2)\)（先让尺度趋于无穷）。固定差 \(+2\) 也成立，另一端还可以直接取真素数。**不是**对锁定部分的界，也不是对 R81 全权有号门的解。

本页是对一份筛奇偶工具稿的独立数学评注。原附件不随文分发。

## 1. 两类整数同一说法

统一大尺度记为 X，\(L=\log X\)，取以下任一情形：

- 反射：X 为偶数，\(I=[X/3,2X/3]\)，\(m(x)=X-x\)，\(C_X=\prod_{p>2}(1-(p-1)^{-2})\prod_{p\mid X,p>2}(p-1)/(p-2)\)；
- 平移：\(I=(X,2X]\)，\(m(x)=x+2\) 或 \(x-2\)，\(C_X=\prod_{p>2}(1-(p-1)^{-2})\)。不把 X 的素因子带入此式。

记 \(m(x)=A+\epsilon x\)，\(\epsilon=\pm1\)，\(A\in\{X,2,-2\}\)。令
\[
 \Gamma_g(m;X)=\sum_{d\mid m}\mu(m/d)g(\log d/L), \qquad g\in C_c^\infty(\mathbb R)
\]
且 g 固定。设 \(0<\lambda<a,\ b=1/2-\delta,\ b-a>\lambda,\ \delta\ge0\)。把 x 中的全部 \(p<X^\lambda\) 按重数相乘得 T，余下称大素。**未锁**意为对 x/T 的每个除数 S，\([S,ST]\cap[X^a,X^b]=\varnothing\)。定义
\[
 H_b(x)=\sum_{\substack{d\mid x\\ X^b\le d\le x/X^b}}\mu(d)\big(\tfrac12\log x-\log d\big),\qquad \eta=\delta+1/L .
\]
则对 \(Z(m)=|\Gamma_g(m;X)|,\ 1_{\mathbb P}(m)\) 或 \(\Lambda(m)/L\)，均有
\[
 \boxed{\quad\sum_{x\in I,\ {\rm 未锁}}\frac{|H_b(x)|}{L}Z(m(x))
  \ll_{\lambda,g} \eta^2\, C_X\frac X{L^2}.\quad}                  \tag{A}
\]
常数与 \(\delta\) 无关；但若 g 随 \(\delta\) 改变，不能默认 Fourier 常数一致。取真 Λ 时，未归一化总和是 \(O_\lambda(\eta^2 C_X X)\)。这是真双对数尺度，不是把未加权 \(o(X)\) 当作足够小。

## 2. 联合上筛：模计数和原文漏掉的互素

先证对整数 \(U\ge1,\ \omega(U)\le K,\ X/U\ge X^\lambda/2\)，无须 \((U,A)=1\)，
\[
 \sum_{\substack{Q\ {\rm prime}\\ UQ\in I}} Z(A+\epsilon UQ)
 \ll_{\lambda,K,g} C_X \frac{X}{U L^2},\qquad Z=|\Gamma_g|,\ 1_{\mathbb P}. \tag{B}
\]
对于素幂，以下 Euler 分解仍然精确：取 \(e(t)=\exp(2\pi it)\)，则
\[
 |\Gamma_g(m;X)|\le\int|\widehat g(t)|\prod_{p\mid m}|1-e(-t\log p/L)|\,dt
\]
因为换元 \(d=m/r\) 后 Möbius 函数只筛不同素数。取 \(y=X^{\lambda/(100(1+|t|))}\)。总是略去 \(p\le3\) 及 \(p\mid U\)，这些素的价至多 \(2^{K+2}\)。**即使 \(p\mid (U,A)\) 从而对每个 Q 都自动整除 m，也如此**。这补足第 43→58 行；不可用“p|U 不入 m”代替。

对其余 \(p\le y\)， \(w_p=2\pi|t|\,\log p/L<1\)。独立地以概率 \(1-w_p\) 禁止 \(A+\epsilon UQ\equiv0\bmod p\)，并始终禁止 \(Q\equiv0\bmod p\)（\(Q\gg X^\lambda>y\)）。若 \(p\mid A\) 两禁类重合。这一随机幸存概率恰给真素 Q 的小素权上界。记给定抽样下禁类数为 \(\rho(p)\in\{1,2\}\)。对 \(p>y,\ p\nmid U,\ p\mid A\)，若 p 还整除 m，则 \(p=Q\)，故所有这类额外损失合计至多 2，可在扩到非素候选 Q 之前略掉。

其余 \(p>y\) 各付 2。先去掉 \(p>X^{\lambda/4}\) 的 \(O_\lambda(1)\) 枚，然后按顺序贪心分块，每块积至多 \(X^{\lambda/4}\)。相邻两块之积超过此限，且总积至多 \(3X\)，所以不超过 \(h=\lceil8/\lambda\rceil+2\) 块。取含素数最多的一块（空时取 1），所有大素权被下式支配到常数：
\[
 \sum_{\substack{B\mid m,\ B\le X^{\lambda/4},\ B\ {\rm squarefree}\\
           p\mid B\Rightarrow p>y,\ (B,AU)=1}} D^{\omega(B)},\qquad D=2^h.
\]
固定 B 后 Q 落在唯一可逆类 mod B。小素只在 \((y^{2^{-i-1}},y^{2^{-i}}]\) 中逐区以 \(2(i+2)\) 阶 Bonferroni 上截，\(i=0,1,\ldots\)。上截在每个点非负，可相乘。每个乘出的平方自由小模 q 只出现一次（素数分区互斥），且
\[
 \log q\le(\log y)\sum_{i\ge0}2(i+2)2^{-i}=12\log y .
\]
固定 B、q，CRT 给区间长度 \(|I|/U\) 乘 \(\rho(q)/(Bq)\) 再加 \(O(\rho(q))\)，其中 \(\rho(q)=\prod_{p\mid q}\rho(p)\)。**主项同样含 \(\rho(q)\)**，此处按素数乘积的局部密度处理。求绝对余项得
\[
 \ll\sum_{B\le X^{\lambda/4}}D^{\omega(B)}\sum_{q\le y^{12}}2^{\omega(q)}
 \ll_\lambda X^{.37\lambda}L^{O_\lambda(1)}=o_\lambda(X/(UL^2)),
\]
由固定阶除数上界。没有函数域的零取整误差。

每区 \(s_i=\sum \rho(p)/p\le C_0\) 一致（Mertens），\(\rho(p)/p\le2/5\)。故该区真实 Euler 密度至少 \(\exp(-2C_0)\)，上截减真实不超过 \(C_0^{2i+5}/(2i+5)!\)。乘过各区相对损失有界。对抽样取期望后，正常素的因子为 \(1-(2-w_p)/p\)，\(\sum w_p/p\ll1\)。 \(p\mid A\) 处相对 \(1-2/p\) 的补偿正是 \((p-1)/(p-2)\)，略去 \(p\mid U\) 仅费 \(O_K(1)\)。因此小素乘积 \(\ll_K C_X/(1+\log y)^2\)。B 的主项付
\(\prod_{y<p\le X^{\lambda/4}}(1+D/p)\ll_\lambda(1+|t|)^D\)，包含 \(y<5\) 的情形。又 \((1+\log y)^{-2}\ll_\lambda(1+|t|)^2/L^2\)，以固定 g 的快速衰减积分得 (B)。取 \(Z=1_{\mathbb P}\) 时不用 Fourier，直接取 \(y=X^{\lambda/100}\)，小素双禁、\(B=1\)，同样证明 (B)。

## 3. 为什么未锁还多省一个宽度

若有 d 进入 H 的闭区间，把 d 的大素部记为 S，写 \(x=SS'T\)。因为 \(d\le ST\) 且 \(d\ge X^b\)，未锁强迫 \(S>X^b\)。**同理将互补除数 \(x/d\) 代入**，得到 \(S'>X^b\)。反之若两者都大，T 的每个除数 t 都有 \(St\in[X^b,x/X^b]\)。所以此处有整块的有限差分，并同时有
\[
 S,S'\in(X^b,2X^{1-b}),\qquad T\le 2X^{2\delta}.                    \tag{C}
\]
每一合格 S 给出的 Möbius 和是
\(\mu(S)\sum_{t\mid T}\mu(t)(\tfrac12\log x-\log S-\log t)\)。
若 \(\omega(T)\ge2\) 它为 0；若 \(T=p^v\) 它为 \(\mu(S)\log p\)；若 \(T=1\) 绝对值 \(\le \eta L\)。以此定义相应非负上界（除以 L 后）为 \(w(T)\)。由 (C) 和 \(\sum_{p\le z}\log p/(p-1)\ll 1+\log z\)，
\[
 \sum_{T\le2X^{2\delta}}\frac{w(T)}{T}
 \le\eta+\frac1L\sum_{p\le2X^{2\delta}}\frac{\log p}{p-1}\ll\eta.
\]
这一步去掉原来的 \(\log(1/\delta)\)。

每个 S 抽出一枚大素 Q，写 \(S=Q V\)，另从 \(S'\) 抽一枚大素 R，写 \(S'=R V'\)；可以不要求 Q 与 R 不同。求上界时枚举所有分解，不用按依赖 Q 的有号权计价。给定 \(T,V,V',R\)，令 \(U=TVV'R\)。因原有 \(Q\ge X^\lambda\)，只需 \(X/U\ge X^\lambda/2\)；\(\omega(U)\le 2+2/\lambda\)。放宽成满足 \(UQ\in I\) 的所有素 Q，用 (B)。对 V、V′ 大素各按重数排列，因因子数有界，且 \(\sum_{X^\lambda\le p\le 2X}1/p=O_\lambda(1)\)，全部倒数价 \(O_\lambda(1)\)。对固定 V′，仍保留 (C) 的
\[
 R\ge X^\lambda,\qquad X^b/V'<R<2X^{1-b}/V',\qquad
 \sum_R1/R\ll_\lambda\eta .
\]
末式用 Mertens（或按二倍段、每段素倒数价 \(O_\lambda(1/L)\)）。这一步再省一个宽度。与 T 的价相乘即 (A)。若 Z 为 \(\Lambda/L\)，真素部分同上；非素幂计数 \(O(\sqrt X L)\)，每一项 \( |H_b|/L\ll_\lambda\eta\)，故可吸收（\(\eta\ge1/L\)）。没有使用正密度双素或有号余项抵消。

## 4. 对主问题的判定

第 4 节是任意偶数 N 的**反射**检验，非固定平移。按其给定定义，\(\Omega=1,2,3,4\) 逐点代入 \(78U-60V-50M+165Q-60B\) 得 \(128,-32,-52,-47\)；三素最大因子超根号时 V 由 3 降到 2，B 恰补回。只核账，不据此认证 Z0001 的外部数值。对固定 +2，(A) 虽然也能取真 Λ，却仍漏掉**全部锁定行**；尤其每个素数 x 都是未锁且 \(H_b(x)=0\)，因为 1 和 x 均不在该中央除子带。R81 的 \(W_+\lambda\) 在素数恰为 −1，且需保留半素层。不能用 (A) 直接代该门，也不能把第 4 节门的比例搬过来。
