# C　固定偶数反射筛中两段模数的共同长度限制

本页沿用[同列二点稿](C-rectangle-pair-test.zh.md) 的五带、真素数轴、粗列、$K_b(J),M_b(J),K_b,M_b,S,H,C_N,T[\lambda,\mu]$ 和 $\epsilon=10^{-12}$。$N$ 为任意趋于无穷的偶数，$L=\log N$。证明只用原稿及本机已有[匹配色散](C-complete-pan-match.zh.md)、[交叉修正](C-complete-pan-cross.zh.md) 的输入，不用 GRH。这里重新核算它们的参数范围。

## 1　结果

在同列二点稿 (C) 中可把水平 $D=N^{.505}$ 换成
\[
 D=N^\theta,\qquad \tfrac12<\theta<37/72,\qquad z=\sqrt D. \tag{1}
\]
$\theta$ 预先固定。权仍须按指定分法分为两列，未证明超过平方根的全模数绝对和。记 $c_*=144/37$。对每个固定 $\eta,A>0$，
\[
 \sum_{w_b=1}\ \sup_{J\subseteq I_b\ {\rm interval}}
 \big[M_b(J)-(c_*+\eta)SK_b(J)\big]_+
 \ll_{\eta,A} NL^{-A},                                      \tag{2}
\]
\[
 \frac{T[\lambda,\mu]}{S^2C_N}\le
 (c_*+\eta)(1+\epsilon)\big[(1-\lambda)^2-(1-\mu)^2\big]
 +O_{\eta,A}(L^{-A}),\qquad 0\le\lambda\le\mu\le1 .           \tag{3}
\]
(2) 是正超额总和，不是逐列的上限。(3) 的两个端点可随 $N$ 变。特别地 $\limsup T_N/(S^2 C_N)\le (144/37)(1+10^{-12})<3.892$，仍大于原充分门槛 $1.0001$。

## 2　保持同一分解，不再独立放大两个尺度

取同列二点稿 §2 的完整独立区间盒。写 $X=N,\ n=a\asymp V$ 为真素数，$m=b\in[M,1.01M]$，$MV\asymp N,\ N^{.0009}\le V\le N^{.494}$，整盒 $N/4\le mn\le3N/4$。大模数步骤中 $m$ 轴允许任意模不超过 1 的系数。置
\[
 \delta=\min(.0002,(37/72-\theta)/10)>0,\quad
 Q=\max(1,V N^{-\delta}),\qquad R_*=N^\theta/Q.
\]
对所需良分解权取 $q\le Q,r\le R_*$ 的分离系数。分别按 $q\asymp P,\ r\asymp R$ 二进切盒，左端为 $P,R$。此处 $P$ 是模数因子尺度。$4PR\le D_0=\sqrt N/L^{B_0}$ 的盒用原稿低模数估计。余下均取**整盒**，于是
\[
 N^\delta\le V/P\le 4VR_*/D_0
      \le 4N^{\theta-1/2+\delta} L^{B_0},\qquad
 VR\le VR_*\le N^{\theta+\delta}.                           \tag{4}
\]
第二式利用同一分解中的 $R\le N^\theta/Q$。单用 $PR\le N^\theta$ 再乘第一式的 $V/P$ 上限会多付一次 $\theta-1/2$。因为 (4) 允许 $V/P>N^{.009}$，不能直接引用旧定理的结论。

## 3　重算色散证明

对 (4) 的盒及独立、模不超过 1 的 $\alpha_m,\gamma_q,\lambda_r$，须证对任意固定 $E>0$
\[
 \sum_{m,n,q,r:(qr,N)=1}\alpha_m1_{\mathbb P}(n)\gamma_q\lambda_r
 \left(1_{mn\equiv N\bmod qr}-\frac{1_{(mn,qr)=1}}{\varphi(qr)}\right)
 \ll_{\theta,E} NL^{-E}.                                    \tag{5}
\]
以下使用[匹配稿 §2–5](C-complete-pan-match.zh.md) 的平方、CRT、Poisson 与[跨平方根稿 §2–3](C-complete-pan-cross.zh.md) 的交叉项处理，参照[前者独审](C-pan-match-review.zh.md)及[后者独审](C-pan-cross-review.zh.md)。逐项列出改参后的损失。常规除数函数的逐点 $N^{o(1)}$ 仅用于已得固定幂节省处。

对 $(m,q)$ 一起 Cauchy，平滑窗仍取支撑 $[.95,1.05]$、在 $[1,1.01]$ 上至少为 1 的非负固定窗。扩张后 $mn<N$。外方代价 $O(MP)$，目标是内方相对 $\mathcal B=MV^2/P$ 有任意对数幂节省。令 $r_1=gu,\ r_2=gv,\ (u,v)=1,\ G=N^{\delta/20}$。短轴是单个素数，不需要平方满部分截断，$n_1\ne n_2$ 时 $h=(n_1,n_2)=1$。

**零频和对角。** 原稿 (4) 的合并零频仍是
\[
 \frac{M\widehat W(0)}{qguv}
 \left(1_{n_1\equiv n_2\bmod qg}-\frac1{\varphi(qg)}\right),
 \qquad (n_i,qr_i)=1 .
\]
$g>G$ 的合并零频及单独进程零频相对费用 $\ll N^{o(1)}(G^{-1}+P/V)$，由相容对数 $O(V^2/(Pg)+V)$ 求和。对角真计数和单独进程对角零频相对费用 $\ll N^{o(1)}P/V$。真计数用 $q,r_1,r_2$ 均来自同一非零差的约数。非对角 $g>G$ 的真计数先固定 $m,n_1$，$qg\mid N-mn_1$，而 $n_2$ 的差是非零 $qg$ 倍数，可选 $O(V/(Pg))$ 种。其余模数重数由两非零差控制，故相对费 $\ll N^{o(1)}/G$。

$g\le G$ 的合并零频使用跨平方根稿 §3 的素数短列均方，取其中 $t=1$。其证明只需 $PG/V\le N^{-19\delta/20}$ 和 $\log V\gg L$。具体按 $c=qg$ 分 $\tau(c)\le L^{B_1}$ 与补集，前者对本原导子 $>L^{B_2}$ 用乘法大筛，小导子用 Siegel–Walfisz；整除条件 $s\mid n$ 若 $s>1$ 则至多一枚素数，$s=1$ 时排除 $n\mid r$ 至多 $O(L)$ 枚。补集用除数矩。按[跨平方根独审 §3](C-pan-cross-review.zh.md) 的 $1/(s\,{\rm conductor})$ 计费，归一上界为
\[
 \ll L^{C}\left[
 L^{2B_1}(PG/V+L^{-B_2})+L^{-B_1}
 +L^{2B_1+B_2-2A'}\right].
\]
依次增大 $B_1,B_2,A'$ 可付开平方所需精度，$C$ 为固定常数。


**两均值与交叉项。** 两均值积取整相对费 $M^{-1}N^{o(1)}$。交叉项不可用旧的 $PR/M$ 取整界。照跨平方根稿 §2，置 $k=qr_1$，第二边互素条件按 $\ell\mid r_2,\ (\ell,k)=1$ 反演。合并后的分离系数绝对值 $\ll N^{o(1)}V/(P\ell)$。$\ell>N^{.001}$ 时先按非零差取 $k$，进程与其均值各付 $O(N^{o(1)}\mathcal B/\ell^2)$。较小 $\ell$ 取 $m=\ell m',\ z'=\ell n$，尺度 $Y=\ell V\le N^{.495}$。对 $m'$ 作 Poisson，设 $d_0=\log(PR)/L,\ v_0=\log Y/L$。非零频按[原交叉项的三线性计算](C-complete-pan-cross.zh.md) 提出 $V/(P\ell)$ 后，两指数至多
\[
 \begin{aligned}
 .15+.7(d_0+v_0)+.25\max(d_0,v_0)
 &\le .15+.7(.514+.495)+.25\cdot.514=.9848,\\
 .875(d_0+v_0)+.125\max(d_0,v_0)
 &\le .875(.514+.495)+.125\cdot.514=.947125 .
 \end{aligned}
\]
同一固定光滑窗给高频任意次衰减，低频段分别带 $s^{17/20},s$，$s=F M/(\ell PR)$。恢复系数及调和和后相对费 $O(N^{-.015+o(1)})$，另一交叉项对称。这里 $PR\le N^\theta<N^{.514}$。

**两真实进程的非零频。** 只留 $g\le G,\ n_1\ne n_2$。相容条件 $n_1-n_2=qg j$，$j\ne0$。因 $h=1$，匹配稿 (7) 的末项消失。置
\[
 F_0=\frac{PR^2}{gM},\qquad J_0=\frac V{Pg},\qquad
 Z=\frac{VR}{g},\qquad F_0J_0\asymp Z^2/N .
\]
匹配稿 §5 的 Fourier 恢复差式只用无权 $q$ 区间的 Dirichlet 核，因 $q$ 的原系数已经由 Cauchy 移除。对每个 $0<|j|\ll J_0$，三线性估计的长组为 $n_2u,n_1v$，两者尺度 $Z$；整数参数为 $\pm Nj$，且 $N|j|F/Z^2\ll F/F_0$。用[已核对的 Bettin–Chandee 两项](C-complete-pan-bc.zh.md) 给每个二进频段的上界
\[
 \frac{N^{o(1)}}{F_0}(1+F/F_0)^{-6}
 \left[(F Z^2)^{17/20}Z^{1/4}
 +(F Z^2)^{7/8}(F Z)^{1/8}\right].
\]
衰减由固定光滑窗多取若干阶得到，频率小幂按同法支付。二进求和可代 $F=F_0$。利用 $F_0^{-1}/\mathcal B=1/(gZ^2)$，再付 $O(J_0)$ 个 $j$，相对代价
\[
 \ll \frac{N^{o(1)}}g
 \left[J_0^{3/20}N^{-17/20}Z^{33/20}
       +N^{-1}Z^{15/8}\right].
\]
没有模 $h$ 的额外余类，$g$ 外和至多付调和损失。由 (4) 两指数分别至多
\[
 \begin{aligned}
 \tfrac3{20}(\theta-\tfrac12+\delta)-\tfrac{17}{20}
     +\tfrac{33}{20}(\theta+\delta)+o(1)
 &=\tfrac95(\theta+\delta-37/72)+o(1),\\
 -1+\tfrac{15}{8}(\theta+\delta)&<-1+\tfrac{15}{8}\tfrac{37}{72}<-.036 .
 \end{aligned}                                             \tag{6}
\]
这两项均有固定幂节省。各项合并、开平方得 (5)。临界点 $37/72$ 本身未由此证明。

## 4　回到筛和真列

把 (5) 代入[同列二点稿 §2–4](C-rectangle-pair-test.zh.md)。简核其余步骤的范围。

* $d\le D_0$ 的绝对余项依旧由大筛和素数短轴的小导子界给出。由单位类均值换到 $1/\varphi(d)$ 的调和尾仍有 $N^{-.0002}$ 因子，因为 $ab$ 的素因子均 $>N^{.0002}$。删去 $a\mid N$ 的费用仍为 $N^{1-.0009+o(1)}$。这些估计只需 $D\le N$。
* 两因子分别限 $q,r\mid\Pi(z)$，再对 $(q,r)=1$ 作 Möbius 反演。小公因子限制分入两轴，大公因子 $l>L^{J'}$ 仍强迫 $l^2\mid N-ab$，真项和均值分别付 $NL^{-J'/2+O(1)}$ 与 $NL^{-J'+O(1)}$。故得到 (1) 所指的良分解余项，精度为任意固定对数幂。
* 采用原稿 §3 已核的线性筛，$z=\sqrt D,\ s=2$，上函数 $F(2)=e^\gamma$。$N-ab\ge N/4>z$，乘 $L$ 覆盖真素数对数权，所得系数为 $L/\log z=2/\theta$ 加任意固定小误差。对给定 $\eta$ 先选固定 $\theta<37/72$ 使 $2/\theta<c_*+\eta/4$，再定筛精度和 $N$ 的下限。各列任意区间的端格总损失仍为 $O(N L^{2-K}+N^{.999}L)$，取足够细的对数网格得 (2)。
* 第二端使用 (2) 的较小余量版本，第一端保留真素数。原带间距首矩仍用原来 $ad\le N^{.4984+o(1)}$ 的普通 BV，未把 $D$ 代入那一步。由原稿 (E)、(F) 同样得到 (3)。其中 $1+\epsilon$ 是已证首矩的固定精度，不能直接去掉。

## 5　什么被排除了

令 $r_b=M_b/(SK_b)$，设 $\kappa=3.92$。对每个固定 $A>0$，
\[
 \sum_{w_b=1,\ r_b\ge\kappa}M_b\ll_A NL^{-A}.
\]
因为在此集合 $M_b-(c_*+.01)SK_b\ge(1-(c_*+.01)/\kappa)M_b$，括号严格正。故这些列在 $A'$ 的真实 $V$ 加权质量为 $o(1)$，在 $T_N$ 的归一化质量也为 $o(1)$，后者只须另付 $M_b/K_b\le L$。特别适用于 $b\ge N^{.51}$ 的大素数列。

[换位对照 §4–5](C-rectangle-switch.zh.md) 及[勘误](C-rectangle-switch-erratum.zh.md) 中，全部高大素数列密度为 $400/101+o(1)>3.92$，对应 $V$ 归一质量超过 $3.19$。因此该**具体**构造违反刚证的真实约束。排除它靠的是反射端 $N-ab$ 的真素性，未对 $b$ 逐模应用任何超平方根素数分布。低于 $\kappa$ 的列仍可集体偏高，尤其 (3) 尚不能推出 $1.0001$，也不能仅由排除两端饱和得到 $A'$ 所需上限。
