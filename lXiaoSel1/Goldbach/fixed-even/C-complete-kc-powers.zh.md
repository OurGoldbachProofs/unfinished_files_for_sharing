# C　任意权的真素数对误差与按素模取余的幂序列

采用项目 Dirichlet GRH，唯一沿用的分析输入为 [平移稿第 2 节 (4)](C-complete-kc-shifted.zh.md) 的真素数加法扭和。结论逐个尺度、逐个平移成立，不是对给定单点的证明。本文也量化直接把全权估计或 KC 边界系数用于该单点的损失。

## 1　全权不等式

令 \(N\) 充分大，\(L=\log N,\ \ell=\log L\)，\(I=[N/4,3N/4]\)。在
\[
 \mathcal H=[7N/8,9N/8]\cap2\mathbb Z
\]
中定义
\[
 B(M)=\sum_{\substack{p+q=M\\p,q\in I\ {\rm prime}}}\log p\log q,\qquad
 \Delta_M=N/2-|M-N|,\qquad
 R(M)=B(M)/N-\mathfrak S_M\Delta_M/N ,
\]
其中 \(\mathfrak S_M=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,\ p\mid M}(p-1)/(p-2)\)。对 \(\gamma:\mathcal H\to\mathbb C\) 设
\[
 \mathcal E_r(\gamma)=\sum_{t\in\mathbb Z}|(\gamma^{*r})(t)|^2,\qquad
 \widehat\gamma(\alpha)=\sum_M\gamma(M)e(-M\alpha),\qquad e(u)=\exp(2\pi i u).
\]
卷积按整数加法，权在 \(\mathcal H\) 外置零。对每个整数 \(r\ge1\)，有同一个绝对常数使
\[
 \boxed{\displaystyle
 \left|\sum_M\gamma(M)R(M)\right|
 \ll N^{-1/10}\|\gamma\|_1
   + L\big(\sqrt N L^9\,\mathcal E_r(\gamma)\big)^{1/(2r)} .}       \tag{1}
\]
任意 \(R(M)\) 的相位可以吸收到 \(\gamma\)，代价是把右侧能量放宽为 \(\mathcal E_r(|\gamma|)\)。故若 \(\mu\) 为任一概率权，支撑在 \(|R(M)|\ge b\) 的集合内，\(b>0\) 固定，充分大 \(N\) 满足
\[
 \mathcal E_r(\mu)\ \ge\
       N^{-1/2}L^{-9}(c b/L)^{2r},                              \tag{2}
\]
对所有 \(r\) 一致。此处 \(c>0\) 绝对。所有无表示点均满足某个固定的 \(b\)，也允许比独立主项偏大或偏小的点混合出现。

### 推导

记 \(S(\alpha)=\sum_{p\in I}\log p\, e(p\alpha)\)，\(J(\xi)=\int_I e(\xi t)\,dt\)。对互素 \(a,q\)，\(1\le q\le\sqrt N,\ |\xi|\le1\)，有
\[
 S(a/q+\xi)=\frac{\mu(q)}{\varphi(q)}J(\xi)
       +O\big(\sqrt{qN(1+N|\xi|)}L^5\big).                       \tag{3}
\]
这里 \(\mu(q)\) 为 Möbius 函数。在模 \(q\) 单位群上将 \(e(an/q)\) 展成乘法特征，主系数是 Ramanujan 和除以 \(\varphi(q)\)，全部系数的模平方和为 1。对每个特征用前述 (4) 取 \(v=N\xi\) 后 Cauchy 即得，所有参与的素数均大于 \(q\)。

取 \(Q=N^{1/4}\)。在圆周上对每一 \(q\le Q\) 和每一既约 \(a/q\) 作弧 \(|\xi|\le Q/(qN)\)，它们互不相交，因不同分数距离至少 \(1/(q q')\) 而 \(Q(q+q')/N<1\)。弧上 (3) 的误差 \(\ll N^{5/8}L^5\)。弧并总长 \(\ll Q^2/N\)，所有主项的绝对积分之和 \(\ll QL\)，后者用 \(|J(\xi)|\ll N/(1+N|\xi|)\) 逐弧积分并消去 \(\varphi(q)\)。因此 \(S^2\) 在这些弧上换成主项的平方，所有 Fourier 系数的绝对误差均为
\[
 O\big(N^{5/8}L^5 QL+N^{5/4}L^{10}Q^2/N\big)\ll N^{9/10}.
\]

对第 \(M\) 个系数先按同分母求和，得到 \(\mu^2(q)c_q(M)/\varphi(q)^2\) 乘 \(J(\xi)^2 e(-M\xi)\) 的截断积分。完整实线积分为两个 \(1_I\) 的卷积值 \(\Delta_M\)。把弧积分补成全线以及把奇异级数补全的总误差为
\[
 \ll\frac NQ\sum_{q\le Q}\frac{q\,\mu^2(q)|c_q(M)|}{\varphi(q)^2}
       +N\sum_{q>Q}\frac{\mu^2(q)|c_q(M)|}{\varphi(q)^2}
 \ll NQ^{-1/2}\exp(O(\sqrt L))\ll N^{9/10}.
\]
第一项用 \(J\) 的平方尾积分，两和都用
\(\sum_q q^{1/2}\mu^2(q)|c_q(M)|/\varphi(q)^2
\le\prod_{p\mid M}(1+\sqrt p/(p-1))\prod_{p\nmid M}(1+\sqrt p/(p-1)^2)\)。
把 \(p\mid M\) 按 \(p\le L\) 和 \(p>L\) 分开估计。完整级数为 \(\mathfrak S_M\)。

在余弧 \(\mathfrak m\)，由 Dirichlet 逼近取 \(q\le\lfloor\sqrt N\rfloor\)，\(|\xi|\le 2/(q\sqrt N)\)。此时 \(q(1+N|\xi|)>Q\)，而 \(q(1+N|\xi|)\le3\sqrt N\)。式 (3) 两项分别用 \(q/\varphi(q)\ll L\) 和后一个上界，得
\[
 \sup_{\mathfrak m}|S|\ll N^{3/4}L^5,\qquad \int_0^1 |S|^2\ll NL.
\]
后者用 Parseval 和素数定理。最后
\[
 \frac1N\int_{\mathfrak m}|S|^2|\widehat\gamma|
 \le\frac1N\left(\int |S|^2\right)^{1-1/(2r)}
             \big(\sup_{\mathfrak m}|S|^2\big)^{1/(2r)}
             \|\widehat\gamma\|_{2r}.
\]
由 \(\|\widehat\gamma\|_{2r}^{2r}=\mathcal E_r(\gamma)\) 即得 (1)，常数无需随 \(r\) 增长。

## 2　直接的 \(B_r\) 集用法及其适用范围

若集合上两个 \(r\) 元组的和相同就只能互为排列，称之为 \(B_r\) 集。加权 Cauchy 或直接展开给
\(\mathcal E_r(|\gamma|)\le r!\|\gamma\|_2^{2r}\)。因此在任意这样的子集中，\(|R|\ge b\) 的点不超过
\[
                 O_b\big(rL^2(\sqrt N L^9)^{1/r}\big).           \tag{4}
\]
取 \(r=\lfloor L/(6\ell)\rfloor\) 时右边为 \(O_b(L^6/\ell)\)。确实可以在 \(\mathcal H\) 中放入 \(\asymp L^6\) 个 \(B_r\) 点。取 \(q\) 为不超过 \((N/16)^{1/r}\) 的最大 2 幂，在 \(\mathbb F_{q^r}\) 中取乘法群生成元 \(\theta\)。对 \(u\in\mathbb F_q\) 取 \(a_u\in[0,q^r-2]\) 满足 \(\theta^{a_u}=\theta+u\)。两边各 \(r\) 项的和模 \(q^r-1\) 相同，则两个首一多项式 \(\prod_i(T+u_i)\) 之差在 \(\theta\) 处为零，而次数 \(<r\)，故由最小多项式及唯一分解两组相同。取 \(2a_u\) 再作合适偶平移即可。更一般地，只要所有点落在 \(\mathcal H\)，任意非零整数倍和整平移均保持整数 \(B_r\) 性质。

## 3　不要求 \(B_r\) 的模幂族

固定 \(1/2<\theta\le1\)，记
\[
 \tau=2\theta-1,\quad
 X=N^\theta/32,\qquad
 K=\left\lceil L^{3+2/\tau}\right\rceil,\qquad
 r=\left\lfloor\frac{\tau L}{4\ell+(\tau/\theta)\log\ell}\right\rfloor .
\]
对 \([X,2X]\) 中的素数 \(m\) 取
\(x_j=2^j\bmod m\in[0,m-1]\)，\(0\le j<K\)。除去比例 \(O_\theta(1/L)\) 的模数，其余每个模数有如下同时结论。

* 全部 \(x_j\) 互异。对任意整数 \(a,d\)，\(d\ne0\)，只要 \(M_j=a+d x_j\) 均在 \(\mathcal H\)，就有
\[
 \boxed{\displaystyle
 \frac1K\sum_{j<K}|R(M_j)|\ll_\theta\ell^{-\tau/(4\theta)} .}       \tag{5}
\]
* 因而可同时任意选取 \(|u_j|\le1\) 作有号均值测试。对每个上述位置，除去 \(o(K)\) 点外都有 \(B(M_j)=(1+o(1))\mathfrak S_{M_j}\Delta_{M_j}\)，可取相对误差与被删比例均 \(O_\theta(\ell^{-\tau/(8\theta)})\)。用 \(\log p=L+O(1)\) 还原成有序素数对数，主项再除以 \(L^2\)。
* 可令 \(a=N-2,\ d=2\)（\(N\) 偶），使 \(M_0=N\) 并把全部点放在 \([N,N+N^\theta/8]\)。\(\theta=1\) 时每批只有 \(\lceil L^5\rceil\) 个点，\(\theta=3/4\) 时为 \(\lceil L^7\rceil\) 个。下述模数选择只检查有限加法计数，无须以表示数作筛选。

### 模数选择证明

原始幂 \(2^j\) 满足
\[
 \int_0^1\left|\sum_{j<K} e(2^j\alpha)\right|^{2r}d\alpha
 \le 4(16K)^r r!.
\]
事实上非空的带 \(\pm1\) 系数的互异幂不能相消，因为最大项超过其余项之和。故取 \(u_j=\cos(2\pi 2^j\alpha)\) 或全部取正弦，都有 \(\int\prod(1+s u_j)=1\)。当 \(|s|\le1/2\)，用 \(e^{s u_j}\le(1+s u_j)e^{2s^2}\)，当 \(|s|>1/2\) 直接用 \(e^{|s|K}\le e^{2s^2K}\)。于是实部、虚部两向的指数矩均至多 \(e^{2s^2K}\)。取 \(s=t/(4\sqrt2 K)\) 和相反数，得到模至少 \(t\) 的测度至多 \(4e^{-t^2/(16K)}\)，积分得所述矩界。

定义整数
\[
 A_m=\#\{(\mathbf i,\mathbf j)\in[0,K)^{2r}\cap\mathbb Z^{2r}:
                  \sum_{\nu\le r}2^{i_\nu}\equiv\sum_{\nu\le r}2^{j_\nu}\pmod m\}.
\]
两边整数和完全相同的部分已由上一矩界控制。每个其余有序组的和差非零且绝对值至多 \(r2^K\)，因此落在 \([X,2X]\) 内的素因子至多 \(O_\theta(K/L)\) 个。素数定理给出此段素数 \(\asymp_\theta X/L\) 个，所以额外部分对 \(m\) 的平均至多 \(O_\theta(K^{2r+1}/X)\)。Markov 及对 \(2^i-2^j\ne0\) 的同样计数给出，除去 \(O_\theta(1/L+K^3/X)\) 比例外，全部 \(x_j\) 互异并且
\[
              A_m\le 4(16K)^r r!+L K^{2r+1}/X.                  \tag{6}
\]
可按从小到大取首个同时通过互异性与 (6) 的模数，\(A_m\) 直接用 \(\mathbb Z/m\mathbb Z\) 上的 \(r\) 次卷积平方和计算。未断言选择算法在 \(\log N\) 上多项式时间运行。

任一非零整倍和平移后的普通整数等和都给出原来的模 \(m\) 等和。式 (1) 对每点取相反相位作绝对均值，再以 (6) 放宽能量，得
\[
 \frac1K\sum_{j<K}|R(M_j)|
 \ll N^{-1/10}
   +L(\sqrt N L^9)^{1/(2r)}
              \left(\sqrt{r/K}+(LK/X)^{1/(2r)}\right).           \tag{7}
\]
此处 \(r\to\infty\)，\(L^{O_\theta(1)/r}=1+o(1)\)，并且
\[
 N^{1/(4r)}
 =(1+o(1))L^{1/\tau}\ell^{1/(4\theta)},\qquad
 N^{-\tau/(4r)}
 =(1+o(1))L^{-1}\ell^{-\tau/(4\theta)} .
\]
式 (7) 的第一项括号贡献 \(\ll_\theta\ell^{-1/2+1/(4\theta)}\)，第二项贡献 \(\ll_\theta\ell^{-\tau/(4\theta)}\)。两者同阶，得到 (5)。

## 4　单个偶数和 KC 任意系数的边界

第一，(1) 的能量项不能借有号权在某个点上压低。对任意 \(M_0\)，Parseval 及概率空间上的范数单调性给
\[
 \mathcal E_r(\gamma)^{1/(2r)}=\|\widehat\gamma\|_{2r}
          \ge\|\gamma\|_2\ge|\gamma(M_0)|.
\]
故把 (1) 的右端作为误差预算，单位目标系数至少要计入 \(L\)，与 \(r\) 无关。先做多次检验再按三角不等式拼出该单位系数，仍有同一下限。更直接地，在标量层面假设 \(R\) 只在 \(M_0\) 为 \(-\mathfrak S_{M_0}\Delta_{M_0}/N\)，其他处全为零。因 \(\mathfrak S_{M_0}\ll\log L\)，这个向量通过所有 (1)、(2)、(5) 的必要估计，即便把 \(M_0\) 放到所有平移序列的首点。它不是一组实际素数对的构造，只说明尚缺迫使一个误差延伸到许多点的算术关系。

第二，对 [KC 标记稿 (2)](C-complete-kc-marked.zh.md) 允许的任意 \(|c(z)|\le1\)，把 \(c\) 在至多 \(N^{1-\eta}\) 个位置重新指定为模不超过 1 的值，任意固定 \(\eta>0\)，对双线性式所造成的变化只有 \(N^{1-\eta+o(1)}\)。事实上标记乘积 \(a\le\exp(kL^\beta)=N^{o(1)}\) 且其个数亦至多此数，\(V\gg_k1\)。给定 \(a,z\) 后 \(mn=N-az>0\) 的方案数至多 \(\max_{u\le N}\tau(u)=N^{o(1)}\)，固定对数幂系数也可吸收。与任一固定 \(NL^{-A}\) 误差相比该变化为小量。特别地，取 (2) 的 \(r=1\) 与均匀概率，得中段固定偏差集大小 \(O_b(\sqrt N L^{11})\)。若通过一张每个目标至多 \(N^{1/2-\eta}\) 个原像的映射 \(z\mapsto M(z)\)，在 \(c(z)\) 中标出这些坏点，则其全部信号仍落在上述可忽略范围（可减小 \(\eta\)）。只标一个指定坏点，甚至允许 \(N^{1-\eta}\) 个原像。这个计算针对直接在末列系数标注坏点的用法，没有排除通过其他变量使坏点有广泛算术影响的可能。

## 5　现有结果的位置

* [Yafu Wang, 2612.00686v1，摘要及第 1 节](https://hexagonmath.org/pdf/2612.00686v1) 论述少表示集合上所有非空子集的增长阶能量，所列 \(29/225\) 与 \(3087/25000\) 的验证范围有别。本文未复核其证明。仅用 (2) 的 \(r=1\) 得到的 \(1/2\) 指数弱得多，不能用于宣称改进该少表示集合的基数上界。这里直接取真实中段主项的任意复权误差，且 (1) 对 \(r\) 无上限。
* [Visio–Vanitas，仓库概述](https://github.com/Visio-Vanitas/goldbach-polylog-bose-chowla) 和 [论文原稿，有限域构造及 Hölder 计算](https://raw.githubusercontent.com/Visio-Vanitas/goldbach-polylog-bose-chowla/main/paper/main.tex) 已使用 Bose–Chowla 集及高偶矩，列出不依赖 GRH 的版本和采用 GRH 的每段 \(8.2+\epsilon\) 等指数。本文第 2 节沿用该构造，采用项目 GRH 推出 (3) 的扭率依赖和相应每段参数。第 3 节的对象是对素模取余后的普通二次幂族，允许大量模等和，给出可复核的选择条件及全部可放置的平移、整倍上的中段绝对均值。没有证明未取模的任一预定稀疏序列，也不主张首创。本文未作 Lean 编译或对外提交。
