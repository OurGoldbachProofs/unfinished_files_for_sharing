# C 组 Kummer 推论独立复核

[原稿](../C/transfer.zh.md) SHA-256 为 275348712A07F4208BE9653934F578C7820C7F4B7A3B66EF5ECD48F2C4CDC4B2。**纸面通过。** 在题设八组定理模型及旧筛的既有解析、积分输入下，对每个充分大偶数 $N=g^h$，$h$ 最大，可在**同一批**多于 $10^{-7}H_N$ 个不同素数 $p$ 上同时保留原稿 (1) 的表示与乘法阶结论。原稿 $T=10^{14}$ 安全。第 5 节另给一项仅收紧常数的推论，$T=10^{12}$ 亦成立。本轮未核验公告证明，未运行 Lean。没有把上轮显式阈值迁给新结论，也没有推出 $1+1$。

## 1　上轮右端确可限于粗集合

对照原始 v1，§2.3 式 (7)、§2.4 和 §3.4、[B153 外权](../../early/workers/unconditional-support-15/astra-physical-rows-153.md)、[B167](../../early/workers/unconditional-support-15/astra-independent-universal-167.md)、[上轮 C §一](../../dual-v2-20261211-r2/C/synthesis.zh.md)及其[逐格独审](../../dual-v2-20261211-r2/reviews/C-independent.zh.md)。以下用上轮已算的有理墙 $b=34559/49374$，不从 v1 定理 3.12 直接降指数。

记 $n=N-p$，$R(n)$ 表示 $n>1,\ P^-(n)\ge N^{100/1149}$，$J$ 表示合格素数或合格半素数，$U$ 表示被排除的半素数。$W'$ 为扣过微标的权。除已扣的截断与平方等误差，逐点有
\[
 R W'-R1_{\Omega(n)\ge3}[W']_+-18\,1_U\ \le\ 18\,R1_J .
\]
集内高秩得非正，低秩用 $W'\le18$，集外即使扣了未限制的坏对也只会减小左侧。根差项按 $(18-a_*)S+a_*S'$ 组合，两个根都在 $R$ 内。改 574 格只调整高秩正部上费。故上轮 $1.4\cdot10^{-7}H_N$ 的下界可用于带 $R$ 的右端。仅有抽象的 $D_b$ 下界时这步不成立。删 $p\mid N$ 及 $p\le\sqrt N$ 至多 $\log N/\log2+\sqrt N$，而 $C_N\ge\prod_{j=3}^\infty(1-(j-1)^{-2})=1/2$，故损失 $o(H_N)$。所余均有 $P^-(N-p)>N^{1/80}$。此处重查了支撑，没有重做 B167 以前的全部积分。

## 2　单元素、次数与一致性

令 $a=2$ 或 $g$。两者都是 $\ge2$ 的非完全幂整数，均整除 $N$，允许随 $N$ 改变。对 $d\ge1$ 令 $\alpha=a^{1/d}>0,\ F=\mathbb Q(\zeta_d),\ K_d=F(\alpha)$。$K_d$ 是 $X^d-a$ 的分裂域。设 $r=[K_d:F]$，相对群通过 $\sigma(\alpha)/\alpha$ 同构于 $\mu_r\subset\mu_d$，所以 $\alpha^r=a^{1/e}\in F,\ e=d/r$。取 $j=[\mathbb Q(a^{1/e}):\mathbb Q]$，对 $(a^{1/e})^e=a$ 取范数得 $e\mid j\,v_\ell(a)$ 对每个 $\ell\mid a$ 成立。各 $v_\ell(a)$ 最大公因数是 1，故 $e\mid j$，再用 $j\le e$ 得 $j=e$。$e\ge3$ 时此实域不含其非实共轭，却是阿贝尔扩张的子域，矛盾。因此 $n_d=[K_d:\mathbb Q]\ge d\varphi(d)/2$。这也排除了偶数 $d$ 时径直假设两域线性无交的风险。

同理在 $F'=\mathbb Q(\zeta_{dm})$ 上，$s=[F'(\alpha):F']$，全体共轭是 $\alpha\mu_s$，相对极小多项式为 $X^s-\alpha^s$。$\alpha$ 整，幂基判别式在每个嵌入下模长为 $s^s a^{s(s-1)/d}$，相对域判别式整除该理想。故 $K=F'(\alpha)$ 有
\[
 \frac{\log|\operatorname{disc}K|}{[K:\mathbb Q]}
 \le\log(dm)+\log s+\frac{s-1}{d}\log a\le4\log N\quad(d,m,a\le N).
\]
取 $m=1$ 还表明 $K_d$ 的分歧素数仅可能在 $ad$ 上。若 $(m,dN)=1$，$K_d\cap\mathbb Q(\zeta_m)$ 处处有限不分歧，Minkowski 界迫其为 $\mathbb Q$。两扩张均 Galois，合成域群为直积。

$p\nmid ad$ 时 $d\mid i_p(a)$ 等价于 $p\equiv1\bmod d$ 且 $a$ 为模 $p$ 的 $d$ 次幂，即上述可分多项式在 $\mathbb F_p$ 完全分裂。附加 $p\equiv N\bmod m$ 后指定的 Frobenius 是 $(1,\sigma_N)$，第二因子为阿贝尔群，故确为一个中心元素、一个单元素共轭类。素数 $p\mid m$ 不可能在目标余类中。删掉 $p\mid dN$ 即使多计也只需 $O(\log N)$。

直接核对 [Sutherland 期刊原文第 32 页命题 4.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C05C4437EB4691A8728D8A41340BC1F0/S205050941500033Xa.pdf/div-class-title-computing-images-of-galois-representations-attached-to-elliptic-curves-div.pdf#page=32) 的第一式。其绝对有效常数对所有 $x>2$ 适用，误差是
\[
 c_1\frac{|C|}{|G|}\sqrt{x}\left(\log|\operatorname{disc}K|+[K:\mathbb Q]\log x\right).
\]
此处基域为 $\mathbb Q$，$|G|=[K:\mathbb Q]=n_d\varphi(m)$，$|C|=1$，因此次数消掉，误差至多 $5c_1\sqrt N\log N$，另有上述删项。没有用命题的最小素数界或未经证实的小常数。第七组 ERH 由解析延拓唯一性覆盖所有这些数域的非平凡零点，足供该命题。无需 Mertens、Chebotarev 之外的附加平均假设，也未假定 $\operatorname{ord}_p(2)$ 与 $\operatorname{ord}_p(g)$ 独立。

## 3　上筛逐项检查

保留 $L=\log N,\ z=N^{1/80},\ M=z^5=N^{1/16}$。对 $j\mid P,\ j\le M$ 这个向下封闭的除数集，反演 $\sum_{j\mid s}\lambda_s\beta(s)=y_j$ 得
\[
 \lambda_s=\mu(s)\frac{b(s)}{\beta(s)G}
 \sum_{u\mid P,\ u\le M/s,\ (s,u)=1} b(u).
\]
$s=1$ 给 $\lambda_1=1$。因 $b(s)/\beta(s)=\sum_{e\mid s}b(e)$，每个 $(e,u)$ 给出唯一的 $eu\le M$，$e=(eu,s)$，故 $|\lambda_s|\le1$。主二次型按 $(s,t)$ 的除数展开恰为 $\sum_j y_j^2/b(j)=1/G$。由此 (4) 使用的余项总数不超过 $M^2$，且每个 $[s,t]\le M^2$。有限截断对反演与权界都无问题。所有除数按 $b$ 归一后，质数入选概率是 $\beta$。两处 $\mathbb E\log j\le2\log z+O(1)$，故保留概率最终大于 $1/2$。

对仅含 $\le L^8$ 素因子的指数，逐次乘至第一次超过固定 $T$，即使有重次也取得 $T<d\le TL^8\le L^9$。筛中去掉 $\ell\mid dN$，尤其 2，不违反 $0<\beta(\ell)<1$。合并上节余项为 $O(N^{5/8}L^{10})$。奇素数局部恒等式给 Mertens 主积常数 $2e^{-\gamma}$，恢复被跳过的奇素数至多乘 $A(N)A(d)$，同时保留双生素数乘积。于是原稿每个 $d$ 的主项系数 $4\cdot3\cdot80=960<1000$ 可用。由 $A(d)\le2d/\varphi(d)$ 与次数界，
\[
 \sum_{d>T} A(d)/n_d\le4\sum_{d>T}\varphi(d)^{-2}
 \le(8/T)\prod_\ell(1+u(\ell)/\ell),\quad u(\ell)=(\ell/(\ell-1))^2-1 .
\]
这是先展开 $(d/\varphi(d))^2$，再用 $\sum_{k>T/v} k^{-2}\le 2v/T$，包括 $v>T$。原稿上界 $8e^{\pi^2/3}<215<256$ 成立。

## 4　三个余区与合并

- $L^8<\ell\le\sqrt N/L^8$。取 $m=1$，即使主项尾按全部整数求和、余项按整数个数估计也只有 $O(N/L^9+N/L^7)=o(H_N)$。
- $\sqrt N/L^8<\ell\le\sqrt N L^8$。$p=1+\ell j>z$，$\ell$ 在筛素数之外。两式 $1+\ell j$ 与 $N-1-\ell j$ 的禁根差为 $N/\ell\bmod v$，故 $v\mid N$ 重合，其余有两根，$v=2$ 确为一根。CRT 后每个余项至多 $2^{\omega(m)}=N^{o(1)}$，不需要均匀素数分布假设。主项积含 2 的固定因子和奇素数的 $C_N$ 修正，合计 $\ll H_N\sum1/\ell$。本区间分 $O(\log L)$ 个倍长段，每段由 $\pi(x)\ll x/\log x$ 付 $O(1/L)$，故 $o(H_N)$。余项合计 $N^{5/8+o(1)}$。若只筛 $p$，则少一个对数，确实不能照此收尾。
- $\ell>\sqrt N L^8$。此时 $\operatorname{ord}_p(a)\le\sqrt N/L^8$，乘积 $\prod_{j\le\sqrt N/L^8}(a^j-1)$ 为正整数，即使 $a=2,j=1$ 也无零因子。其对数除以 $\log 2$ 给相异素数个数上界 $O(N/L^{15})$，对 $a\le N$ 一致。

两个底数并集损失至多 $512000/T+o(1)$ 个 $H_N$。原 $T=10^{14}$ 留 $(1.3488\cdot10^{-7}-o(1))H_N$，严格超过所报系数。$p\nmid N$ 后 $\operatorname{ord}_p(N-p)=\operatorname{ord}_p(g)/\gcd(h,\operatorname{ord}_p(g))$，故确是同一表示上的三个保证。所有小量只依赖 $N$ 和固定 $T$ 的统一界。本节未给它们的生效起点。

## 5　可选的常数推论

保留同一 $z,M$ 和全部旧输入。小 $d$ 那次筛只有 $\beta(\ell)=1/(\ell-1)$，故 $\mathbb E\log j\le\log z+O(1)$。于是 $1/G\le1.3\prod(1-\beta)$ 最终成立。由 $\operatorname{Li}(N)\le1.1N/L$ 和 $2e^{-\gamma}<2$，每个 $d$ 的主项系数可取 $250>1.3\cdot1.1\cdot2\cdot80$。尾积在 2、3 取实值，其余连所有奇整数一起上估，
\[
 \prod_\ell(1+u(\ell)/\ell)
 \le\frac52\frac{17}{12}
 \exp\left(\sum_{k\ge2}\frac1{2k^2}\right)
 <\frac{85}{24}e^{1/3}<5 .
\]
因此单底数费用至多 $(10000/T+o(1))H_N$。以 $T=10^{12}$ 固定重做，两个底数合计不超过 $(2\cdot10^{-8}+o(1))H_N$，仍留 $(1.2\cdot10^{-7}-o(1))H_N$。这只是复核者对原推导的附加常数推论，原稿无需依赖此加强。
