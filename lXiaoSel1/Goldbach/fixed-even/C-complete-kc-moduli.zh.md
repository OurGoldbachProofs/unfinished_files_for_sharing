# C　去掉商中的标记后，大模数上指定余类的绝对平均

本页采用项目 Dirichlet GRH 和 [逐列稿](C-complete-kc-columns.zh.md) 的 (1)。这里 \(q\) 直接遍历普通整数，不要求它带有标记，也不要求商带有任何标记。仅处理指定的余类 \(N\bmod q\)，没有对每个模数另取最坏余类。

## 1　结论

固定 \(0<\gamma<1,\ 0<\eta<1/2\)，令 \(N\) 经过充分大偶数，\(L=\log N,\ I=[N/4,3N/4],\ H=N/2,\ \rho=\varphi(N)/N\)。对任意实数
\[
       e^{L^\gamma}\le A\le N^{1/2-\eta},\qquad Z=N/A,
 \qquad \mathcal Q=\{Z<q\le2Z:(q,N)=1\},
\]
记 \(\Pi(q)=\#\{x\in I:x\text{ 素数},\ x\equiv N\bmod q\}\)。则
\[
 \boxed{\displaystyle
  \sum_{q\in\mathcal Q}\left|\Pi(q)-\frac{H}{L\varphi(q)}\right|
                  =o_{\gamma,\eta}\big(\rho N/L\big).}           \tag{1}
\]
因为 \(\#\mathcal Q=(1+o(1))\rho Z\) 且每项主量 \(\gg A/L\)，所以除 \(o(\#\mathcal Q)\) 个模数外均有相对渐近。用 \(\log x\) 权代替计数、主项改作 \(H/\varphi(q)\)，绝对总误差为 \(o(\rho N)\)。这里仅给固定精度下的极限，没有任意对数幂节省。

本结论是独立可用的模数分布结果。每个表示 \(N=x+aq\) 都有 \(A/8\le a\le3A/4\)。即使 \(q\) 为素数，\(aq\) 也有非平凡因子。没有出现 \(a=1\)。

## 2　选取可插入的标记并控制重复

选 \(0<\alpha<\beta<\min(1/2,\gamma)\)。在 \([L^\alpha,L^\beta]\) 中取连续的完整二倍带 \((\lambda,2\lambda]\)，\(\lambda=2^j L^\alpha\)。每带取 \(\log p\) 在带中的所有真素数 \(p\nmid N\)。选 \(k\) 个带，索引间隔至少 3，使相邻起点之比至少 8。固定 \(k\) 达到 [逐列稿第 1 节](C-complete-kc-columns.zh.md) 的要求。每个选定带各取一枚，令 \(\mathcal B\) 为所有带组下所得乘积 \(b\) 的并。各组不交，共 \(O_k((\log L)^k)\) 组，且
\[
 B_*=\max\mathcal B\le e^{2kL^\beta}=A^{o(1)},\quad
 V=\sum_{b\in\mathcal B}1/b\asymp_k(\log L)^k,\qquad
 R(a)=\#\{b\in\mathcal B:b\mid a\}.
\]
第二式由 Mertens 倒数和及 \(p\mid N\) 的删除成本 \(O(L e^{-L^\alpha})\) 得出，常数还依赖 \(\alpha,\beta\)。

需要的加权方差为
\[
 \sum_{\substack{A/8\le a\le A\\(a,N)=1}}
     \frac{a}{\varphi(a)}
          \left(\frac{R(a)}V-1\right)^2=o(\rho A).              \tag{2}
\]
先记录对 \(W\ge e^{L^\gamma/2}\)、\(W\le 2N\)、固定 \(0<c<C\le 2\) 的一致估计，区间 \(U\subset[cW,CW]\) 任意，
\[
 \begin{aligned}
 \sum_{u\in U,\ (u,N)=1}1&=\rho |U|+O_B(WL^{-B}),\\
 \sum_{u\in U,\ (u,N)=1}\frac u{\varphi(u)}
        &=\rho C_N|U|+O_B(WL^{-B}),\quad
       C_N=\prod_{p\nmid N}\left(1+\frac1{p(p-1)}\right)\asymp1 .
 \end{aligned}                                                  \tag{3}
\]
这里 \(|U|\) 是实长度，允许任意端点，\(B>0\) 固定。第一式对 \(p\mid N\) 的包含排除停在相邻奇偶阶 \(s=O_B(\log L)\)。阶乘尾由 \(\sum_{p\mid N}1/p=O(\log L)\) 控制为 \(O_B(L^{-B})\)，取整损失至多 \(\exp(O_B((\log L)^2))\)。同一证明对 \(e^{L^\gamma/5}\) 以上的尺度也成立。第二式展开
\(u/\varphi(u)=\sum_{d\mid u}\mu^2(d)/\varphi(d)\)，只保留 \((d,N)=1\)。\(d\le\sqrt W\) 用第一式在尺度 \(W/d\)，更大 \(d\) 的实际计数及主密度均由 \(O(W/d)\) 控制，绝对尾 \(O(W^{3/4})\) 足够。

对 \(m=1,b,[b,b']\) 的各个倍数列写 \(a=mu\)。因 \((m,N)=1,\ m\le B_*^2\)，且 \(m/\varphi(m)=1+O_k(e^{-L^\alpha})\)，
\[
 \sum_{\substack{A/8\le a\le A\\(a,N)=1,\ m\mid a}}\frac a{\varphi(a)}
    = \frac{7A}{8m}\rho C_N+O_B(AL^{-B}/m).
\]
这里用 \(u/\varphi(u)\le a/\varphi(a)\le(m/\varphi(m))u/\varphi(u)\)。展开 (2) 的平方。同 \(b,b'\) 互素时 \(1/[b,b']=1/(bb')\)。有重叠时在并集内至多有 \(2k-1\) 枚互异素数，配对重数仅依赖 \(k\)。故
\[
 \sum_{b,b'\in\mathcal B}\frac1{[b,b']}=V^2+O_k((\log L)^{2k-1}).
\]
这证明 (2)，也给出该和 \(O_{\gamma,k}(\rho A/\log L)\)。

现在给定任意 \(0\le c(q)\le1\)。在 \(\Pi(q)\) 中按 \(x=N-aq\) 计数，先删 \(x\mid N\)。至多 \(O(L)\) 个这样的素数，每个 \(N-x\) 仅 \(N^{o(1)}\) 个分解，即使加上 \(R(a)\le N^{o(1)}\)，也只损 \(N^{o(1)}\)。其余项必有 \((aq,N)=1\)。固定 \(a\) 的真素数个数至多
\[
 \ll \frac N{L\varphi(a)}+O(\sqrt N L^2)
 \ll \frac N{L\varphi(a)}
\]
（[项目 GRH 的特征和](C-complete-kc-shifted.zh.md)，\(a\le N^{1/2-\eta}\)）。按 (2)、(3) 作 Cauchy，插入 \(R(a)/V\) 的总绝对变化为 \(o(\rho N/L)\)，对每个 \(c\) 一致。于是
\[
 \sum_{q\in\mathcal Q}c(q)\Pi(q)
 =\frac1V\sum_{b\in\mathcal B}
    \sum_{\substack{q\in\mathcal Q,\ u\ge1,\ (u,N)=1\\
              x=N-buq\in I,\ x\ {\rm prime}}}c(q)
      +o(\rho N/L).                                             \tag{4}
\]

## 3　末列的除数和与主项

在 (4) 用 \(z=uq\)，取末列权
\[
       C(z)=\sum_{\substack{q\in\mathcal Q\\q\mid z}}c(q)\le\tau(z).
\]
在 \((z,N)=1\) 下，\(u=z/q\) 自动与 \(N\) 互素。对每个 \(b\)，将 \(C(z)\) 截顶为 \(L^5\) 的成本至多
\[
      L^{-5}\sum_{z\le N/b}\tau(z)^2\ll N/(bL^2).
\]
这里用 \(\tau^2\le\tau_4\)。故在 (4) 中总成本 \(O(N/L^2)=o(\rho N/L)\)，因 \(\rho\gg1/\log L\)。对每组标记调用 [逐列稿 (1)](C-complete-kc-columns.zh.md)，系数为截顶后的 \(C/L^5\)。固定任意 \(\epsilon>0\)，乘回尺度后，每组误差 \(O_\epsilon(NL^{-3})\)，总组数与 \(V\) 同阶。非负主项可放回未截顶的 \(C\)。得到
\[
 \sum_{q\in\mathcal Q}c(q)\Pi(q)
 \le\frac{1+\epsilon}{V L}
  \sum_{\substack{b\in\mathcal B\\q\in\mathcal Q}} c(q)
        \sum_{\substack{u\in U_{b,q}\\(u,N)=1}}\mathfrak S_{Nuq}
   +o_\epsilon(\rho N/L),\qquad
 U_{b,q}=[N/(4bq),3N/(4bq)].                                    \tag{5}
\]

对奇平方自由 \(d\) 置 \(g(d)=\prod_{p\mid d}(p-2)^{-1}\)。因 \(N\) 偶，
\[
 \mathfrak S_{Nuq}=\mathfrak S_{Nq}
             \sum_{\substack{d\mid u,\ d\ {\rm sf}\\(d,Nq)=1}} g(d).
\]
在区间 \(U_{b,q}\) 中用 (3) 第一式，同样以 \(W=A/b\) 在 \(d=\sqrt W\) 处分开。绝对尾用 \(\sum_{d>\sqrt W}g(d)/d\ll W^{-1/4}\)，由 Euler 乘积 \(\sum g(d)/\sqrt d<\infty\) 得到。结合 \(\mathfrak S_{Nq}\ll\log L\)，对任意 \(B>0\) 有
\[
 \begin{aligned}
 \sum_{\substack{u\in U_{b,q}\\(u,N)=1}}\mathfrak S_{Nuq}
 &=\frac H{bq}\,
       \rho \mathfrak S_{Nq}
         \prod_{p\nmid Nq}\left(1+\frac1{p(p-2)}\right)
                  +O_B((A/b)L^{-B})\\
 &=\frac H{b\varphi(q)}+O_B((A/b)L^{-B}).                       \tag{6}
 \end{aligned}
\]
最后一步逐素数相消。对 \(p\nmid Nq\)，因子 \(p(p-2)/(p-1)^2\) 被倒数抵消。对 \(p\mid N\)，\(p/(p-1)\) 被 \(\rho\) 中的因子抵消。剩余 \(p\mid q\) 给 \(q/\varphi(q)\)。带入 (5) 得
\[
 \sum_{q\in\mathcal Q}c(q)\Pi(q)
 \le(1+\epsilon)\frac HL\sum_{q\in\mathcal Q}\frac{c(q)}{\varphi(q)}
             +o_\epsilon(\rho N/L).                            \tag{7}
\]

## 4　校准总量并还原绝对误差

对 \(a\in[A/8,3A/4]\)，记
\(J(a)=|I\cap[N-2aZ,N-aZ]|\) 为实长度。先删去 \(x\mid N\) 的费用如前。余下 \(x\equiv N\bmod a\) 自动保证 \(q=(N-x)/a\) 与 \(N\) 互素。故由项目 GRH 的算术级数素数定理，对每个 \(a\) 先用对数权计数，再按 \(\log x=L+O(1)\) 去权，得到
\[
 \sum_{q\in\mathcal Q}\Pi(q)
  =\frac{1+O(1/L)}{L}
          \sum_{\substack{A/8\le a\le3A/4\\(a,N)=1}}\frac{J(a)}{\varphi(a)}
       +O(A\sqrt N L^2).
\]
端点开闭差异也含于误差。在该范围 \(A\le N^{1/2-\eta}\)，最后一项是 \(o(\rho N/L)\)。因为 \(J(a)/a\ll N/A\) 且总变差 \(O(N/A)\)，对 (3) 第二式分部求和，主和为
\[
 \rho C_N\int_0^\infty J(t)\,\frac{dt}t+o(\rho N)
               =\rho C_N H\log2+o(\rho N).
\]
最后一个等号将积分换序，每个 \(x\in I\) 允许 \(t\in[(N-x)/(2Z),(N-x)/Z]\)。同一 (3) 在 \(Z\) 尺度给
\(\sum_{q\in\mathcal Q}1/\varphi(q)=\rho C_N\log2+o(\rho)\)。于是 (7) 两边在 \(c=1\)、去掉 \(1+\epsilon\) 后总量相差 \(o(\rho N/L)\)。取 \(c\) 为正偏差列的指标，先令 \(N\to\infty\) 再令 \(\epsilon\downarrow0\)，正偏差和为 \(o(\rho N/L)\)。总量给出同阶的负偏差和，即 (1)。

若改为只取 \(q\) 素数，(1) 的误差尺度不足以自动给出相对平均。该情形需要另行校准。固定余类 \(N\) 的选择、保留整个倍长模数区间及排除指定单点，是本推导的适用边界。未作 Lean 编译、优先性判定或公开发布。
