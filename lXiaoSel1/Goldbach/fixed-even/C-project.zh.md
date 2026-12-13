# C　扣除小分母主弧后，单步极值仍受素数同余结构支配

纸面检验，作用于[对角稿](C-diagonal.zh.md)第 1 节的真权，不引用平台排队中的题目。沿用其字母 $g(t)=1_{t<N,\ t\text{ prime}}\log t,\ m=2\ell\sim N^{2/3}, H=\lceil N/m\rceil,\ n=mH,\ G_a,\ A,B,V,\ f,\ z=z_+$，以及同一好模数 $m$。设 $W$ 为正整数，$W\to\infty$，$W=o(\sqrt{H/\log N})$。在长 $n$ 的离散 Fourier 网格上，把位于下列区域的频率任意删去，删除集对取负封闭：
$$
 \mathcal A_W=\bigcup_{1\le d\le W,\ 0\le b<d}
 \{\xi:\|\xi-b/d\|_{\mathbb R/\mathbb Z}\le 1/(8W^2)\}.
$$
记删后的实序列为 $u$，实际扣掉的能量为 $D=\|z\|_2^2-\|u\|_2^2$。令
$$
 Y_j=\sum_{t\bmod n}u(t)u(t+jm)+(V-D)/(H-1),\qquad 1\le j<H.
$$
**内部结论。** 有
$$
 \sum_{1\le j<H}Y_j=B-R(N),\qquad
 \max_j Y_j\gg N/W^2,\qquad \min_j Y_j\ll -N/W^2.                 \tag{1}
$$
末式的含义是 $\max_j(-Y_j)\gg N/W^2$。不论指定偶数是否有解，两个极值都比漏点强制的平均尺度 $B/(H-1)\sim 2N/H$ 高一个发散因子。给任一批固定分母也可将它们纳入增长的 $W$。这里只否决用上述 Fourier 删除后的单步最大值比对平均门槛。没有排除别的局部修正、有符号加权、或真正的二点算术信息。

## 1　保留对角账目

各模 $m$ 类中 $z$ 的和为零，即离散 Fourier 系数在 $H\mid k$ 时为零，删除后仍成立。所有步的自相关总和为零，零步为 $V+R(N)-B-D$。移项得 (1) 的恒等式。$0\le D\le\|z\|_2^2\le 2E\ll N\log N$。必须将 $D$ 扣回，避免把删除造成的总质量差当成缺失。

## 2　用另一个素模数发现保留下来的能量

取素数 $2W<r<3W$。可选到 $r\nmid m$ 且
$$
 \max_{(a,r)=1}\max_{y\le N}\left|\sum_{p\le y,\ p\equiv a(r)}\log p-y/(r-1)\right|
 = o(N/r).
$$
用[最大型 Bombieri–Vinogradov 定理](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=1)。模数上限 $3W\ll N^{1/6}$，这些素数约有 $W/\log W$ 个。误差和用 $O(N/\log^4 N)$，去素数幂每模只损 $O(\sqrt{N}\log^2 N)$，取其平均即够。因 $\ell\sim N^{2/3}/2$，$r\nmid m$ 自动满足。此处使用普通渐近定理，不需要显式起算点。

取 $w(t)=\sin^2(\pi t/n)$。先对 $r\mid t$ 的坐标加权求和。$g(t)$ 一侧只有 $t=r$ 可能非零。$g(Jt)$ 一侧可以写作 $p\equiv N\bmod r$ 上的 $w(N-p)\log p$，这里 $Jt=N-t\bmod n$。若 $r\mid N$，也至多一项，否则按前述估计分部求和，其和为 $(1/2+o(1))N/r$。用到了 $n\sim N$ 及权的有界总变差。端点 $t=0$ 和可能的补零区均无额外贡献。

在每一个模 $m$ 类内，$w$ 沿 $H$ 个坐标的和为 $H/2$。限制到 $r\mid t$ 后，因步长与 $r$ 互素，沿该类取每 $r$ 个中的一个。分部求和给 $H/(2r)+O(1)$，一致于类。故中心化时两次扣去的类均值各贡献
$$
 \sum_{a\bmod m}(G_a/H)\{H/(2r)+O(1)\}=(1/2+o(1))N/r.
$$
第二次只需将 $G_a$ 换成 $G_{N-a}$。据此
$$
 \sum_{r\mid t}w(t)z(t)\le-(1/(2\sqrt 2)+o(1))N/r.
$$
全体坐标的 $\sum_t w(t)z(t)=o(N)$，这是对两份真权用素数定理及上述整类恒等式。写 $e(x)=\exp(2\pi i x)$。剩余类指示的正交展开给出某个 $1\le a<r$ 使
$$
 \left|\sum_t w(t)z(t)e(at/r)\right|\gg N/r.                       \tag{2}
$$

## 3　有理频率转到离散网格

设 $K(x)=n^{-1}\sum_{0\le t<n} w(t)e(xt/n)$，$\|x\|_n$ 是到 $n\mathbb Z$ 的距离。以零在两端补长，二阶差分的绝对和为 $O(1/n)$。两次求和分部给
$$
 |K(x)|\ll (1+\|x\|_n)^{-2}.
$$
故 $\sum_{k\bmod n}|K(x-k)|=O(1)$，距 $x$ 超过 $T$ 的尾部为 $O(1/T)$。将 (2) 写成 $\sum_k\widehat z(k)K(na/r-k)$。$a/r$ 到每个分母至多 $W$ 的有理数的圆距离至少 $1/(3W^2)$。被删除的项到该点的网格距离均大于 $n/(6W^2)$。由 $\|\widehat z\|_\infty\ll N$，所有这些项合计是 $O(W^2)=o(N/r)$。因此保留的某个 $k$ 有 $|\widehat u(k)|\gg N/W$，且 $H\nmid k$。

## 4　回到真移位

在步长方向取频率 $k\bmod H$，自相关的 Fourier 变换为
$$
 m^{-1}\!\sum_{b\equiv k\bmod H}|\widehat u(b)|^2\gg NH/W^2.
$$
移去对角及补入常数项只费 $O(N\log N)=o(NH/W^2)$。故 $\sum_{j=1}^{H-1}|Y_j|\gg NH/W^2$。有号总和的绝对值至多 $O(N\log N)$，于是正部和负部各有同阶下界。除以 $H-1$ 得 (1)。

**实际作用。** 例如 $W=\lfloor N^{1/8}\rfloor$ 时，两个极值的绝对量均至少为常数乘 $N^{3/4}$，缺失所强迫的平均只约为 $2N^{2/3}$。本结论对每个充分大偶数成立，仍不给出 $R(N)>0$。筛掉小弧的操作是对 $z$ 的对称 Fourier 掩码，不能外推成对所有主弧建模方式的否定。
