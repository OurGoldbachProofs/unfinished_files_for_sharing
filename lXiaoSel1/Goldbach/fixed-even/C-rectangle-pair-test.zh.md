# C　保留一端真素数的同列二点上界

**本轮结论。** 对每个充分大偶数，按[矩形修订稿](C-rectangle-corrected.zh.md) (2) 的原非负权计数。全带二点上界可取独立基准的 $400/101+O(10^{-11})$ 倍，另有任意滑动间距的三角形上界。两端指定极小与极大间距合计至多用去基准的 $0.000076$。中部仍有主项量级的未控超额，未证 (2) 或二元哥德巴赫。本稿为纸面推导，不用 GRH、EH 或素数对渐近。

## 1　量词与常数

写 $L=\log N,\ H=N/(2L)$，$P(v)=1_{\mathbb P}(v)\log v$，$S=2\prod_{p>2}(1-1/(p-1)^2)\prod_{p\mid N,p>2}(p-1)/(p-2)$。取 $X_b=N/b,\ u_b=\log X_b/L$。五带依次以 $.001,.05,.25,.4,.46,.49$ 为分点，分点归右，最右端计入。相应 $\rho$ 依次为 $.0009,.005,.002,.0009,.0002$。令 $w_b=1_{P^-(b)>N^\rho}$，$I_b=[X_b/4,3X_b/4]$。下文 $b$ 取五带正整数，$a,a'$ 均为真素数。写
\[
 K_b(J)=\#\{a\in J\},\quad M_b(J)=\sum_{a\in J}P(N-ab),
 \quad (K_b,M_b)=(K_b(I_b),M_b(I_b)),\qquad C_N=\sum_b w_bu_bK_b\asymp H .
\]
取 $c=400/101,\ \epsilon=10^{-12}$。对任意固定 $\eta,A>0$ 有
\[
 \sum_{b:w_b=1}E_b\ll_{\eta,A} NL^{-A},\qquad
 E_b=\sup_{J\subseteq I_b\ {\rm interval}}
 [M_b(J)-(c+\eta)S K_b(J)]_+ . \tag{A}
\]
这是**按列取任意区间后的正超额总界**。不要求每列分别有小误差。对可随 $N$ 移动的 $0\le\lambda\le\mu\le1$，令
\[
 T[\lambda,\mu]=
 \sum_b\frac{w_bu_b}{K_b}
 \sum_{\substack{a,a'\in I_b,\ a\ne a'\\
      \lambda\le2|a-a'|/X_b\le\mu}}
 P(N-ab)P(N-a'b).
\]
则关于两个端点一致地
\[
 \frac{T[\lambda,\mu]}{S^2 C_N}\le
 (c+\eta)(1+\epsilon)\big[(1-\lambda)^2-(1-\mu)^2\big]
 +O_{\eta,A}(L^{-A}). \tag{B}
\]
尤其 $T[0,1]=T_N$。取 $\eta=10^{-12}$ 得开头的全带常数。旧稿 §6 逐列同时筛 $a,N-ab$ 得 $M_b\ll S K_b/u_b$。此处先把 $a$ 保留为真素数，再利用 $b$ 的自由系数给另一素数上筛。这个自由度允许保留同一列的第一端及两斜率的间距，免去最短带的 $1/u_b$ 损失。

## 2　一个矩形上的筛余项

令 $a\asymp V$ 遍历单个区间中的素数，$b\in[M,1.01M]$ 遍历一个区间。要求整盒 $N/4\le ab\le3N/4,\ MV\asymp N,\ N^{.0009}\le V\le N^{.494}$，只用 $V\gg N^{.001}$ 的盒。任取 $0\le\alpha_b\le1$ 支撑在 $w_b=1$ 上。先限 $(ab,N)=1$。否则 $N-ab$ 不可能素，因为一个共同素因子小于 $N/4$。令
\[
 Z=\sum_{a,b}\alpha_b,\quad \mathcal A_x=\sum_{a,b:N-ab=x}\alpha_b,\quad
 r_d=\sum_{x:d\mid x}\mathcal A_x-Z\frac{1_{(d,N)=1}}{\varphi(d)} .
\]
取 $D=N^{.505}, z=\sqrt D,\ \Pi(z)=\prod_{p<z}p$。要用的余项结论是对每个水平 $D$ 的良分解权 $\Lambda$，每个固定 $E>0$，
\[
 \sum_{d\mid\Pi(z)}\Lambda(d)r_d\ll_E NL^{-E}. \tag{C}
\]
这里良分解指对每个 $QR=D,\ Q,R\ge1$，存在模不超过 1、分别支撑于 $q\le Q,r\le R$ 的 $\gamma_q,\delta_r$ 使 $\Lambda=\gamma*\delta$。**没有**对 $d\le D$ 的绝对值总和作此断言。

若 $(d,N)>1$，余项为零。其余先把均值换成每个 $(a,b)$ 的 $1_{(ab,d)=1}/\varphi(d)$，换出的绝对总费为 $O_E(NL^{-E})$。事实上 $ab$ 的每个素因子 $p>N^{.0002}$，而对任意固定 $j$，
\[
 \sum_{\substack{d\le D\\(ab,d)>1}}\frac{\tau(d)^j}{\varphi(d)}
 \ll_j L^{O_j(1)}\sum_{p\mid ab}\frac1p.
\]
这由 $d=pk$、$\varphi(pk)\ge(p-1)\varphi(k)$ 及除数函数调和矩得到。记换均值后的余项为 $\Delta_d$。

**低模数。** 取 $D_0=\sqrt N/L^{B_0}$，$B_0$ 随目标精度足够大。与[复合行稿 §2](C-conditioned-rows.zh.md) 同一大筛步骤给
\[
 \sum_{d\le D_0,(d,N)=1}|\Delta_d|\ll_E NL^{-E}.
\]
简证如下。按特征展开，主特征恰好消去。对 $d=t\ell$、原始非主导子 $t$，将 $(a,\ell)=(b,\ell)=1$ 吸收进两轴。$t\le L^J$ 时对素数 $a$ 用 Siegel–Walfisz，删去 $a\mid\ell N$ 至多 $O(L)$ 项，$b$ 轴平凡。求和 $\ell$ 仅付 $\sum_{\ell\le D_0}1/\varphi(\ell)\ll L$，小导子个数及特征数只付固定对数幂。$t\asymp T>L^J$ 时固定 $\ell$，由 Cauchy 与乘法大筛得
\[
 \ll\frac{\sqrt{MV(M+T^2)(V+T^2)}}{T\varphi(\ell)}
 \ll\frac{N/T+N/\sqrt V+N/\sqrt M+T\sqrt N}{\varphi(\ell)} .
\]
取 $J,B_0$ 足够大即可。带固定次 $\tau(d)$ 的同式也成立。可先提高无权精度，再用 Cauchy 和
$\sum_{d\le D_0}\tau(d)^{2j}|\Delta_d|\ll_j NL^{O_j(1)}$。后者同余部分按 $x=N-ab$ 汇总，由 $\sum_{x\in[N/4,3N/4]}\tau(N-x)\tau(x)^{2j+1}\ll_j NL^{O_j(1)}$ 给出，均值部分用调和矩。


**分解后较大的模数。** 取
\[
 Q=\max(1,VN^{-.002}),\qquad R=D/Q .
\]
分解后按 $q\in[P_0,2P_0),\ r\in[R_0,2R_0)$ 二进划分，交各自支撑。$4P_0R_0\le D_0$ 的盒用低模数绝对估计，任一 $d$ 的全部重数至多 $\tau(d)$。**其余盒保持整盒**，不加 $qr>D_0$ 的双变量截断。由 $P_0\le Q,\ P_0>D_0/(4R)$，
\[
 N^{.0009}\le \min(V,N^{.002})=V/Q\le V/P_0
 <4VN^{.005}L^{B_0}/Q\le4N^{.007}L^{B_0}<N^{.009}.
\]
故适用[匹配色散 (1)–(2)](C-complete-pan-match.zh.md) 及[真素数短列延伸 §3](C-complete-pan-cross.zh.md)。具体所用结论为
\[
 \sum_{a,b,q,r:(qr,N)=1}\alpha_b\gamma_q\delta_r
 \left(1_{ab\equiv N\bmod qr}
 -\frac{1_{(ab,qr)=1}}{\varphi(qr)}\right)
 \ll_E NL^{-E}
\]
对上述独立区间与任意模不超过 1 的分轴系数成立。此处原稿 $X=N,\ m=b,\ n=a,\ P=P_0$，模数尺度积 $P_0R_0\le D$，短列的 $t=1,\ B=V\ge N^{.0009}$，$a$ 为真素数，故取对数幂版。$(b,N)=1$ 并入系数，剔除 $a\mid N$ 至多 $O(L)$ 个素数，其影响 $\ll N^{1-.0009+o(1)}$，同余部分用 $\tau(N-ab)^2$，均值部分用 $\sum_{d\le D}\tau(d)/\varphi(d)$。此输入的三线性界见[原 Bettin–Chandee 核对稿](C-complete-pan-bc.zh.md)。

还须实现 $qr\mid\Pi(z)$。先分别限 $q,r\mid\Pi(z)$，再对 $(q,r)=1$ 展开 $\sum_{h\mid q,r}\mu(h)$。$h\le L^{J'}$ 时 $h\mid q,h\mid r$ 各自并入系数，色散精度可支付这些项和所有二进盒。较大 $h$ 的同余部分要求 $h^2\mid x=N-ab$。这样的 $x$ 至多 $O(NL^{-J'})$ 个，每个的重数至多 $\tau(x)^3\tau(N-x)$，用 Cauchy 和除数矩得 $\ll NL^{-J'/2+O(1)}$。均值部分至多
\[
 \ll N\sum_{h>L^{J'}}\ \sum_{\substack{d\le D\\h^2\mid d}}
 \frac{\tau(d)}{\varphi(d)}
 \ll NL^{-J'+O(1)},
\]
因为 $\varphi(h^2k)\ge\varphi(h^2)\varphi(k)$，$\varphi(h^2)=h\varphi(h)$，$\tau(h^2)\le\tau(h)^2$，再用二进调和矩。先取 $J'$ 足够大，后取色散误差精度。由此得到 (C)。

## 3　正超额的统一性

用 Matomäki–Shao（arXiv:1512.03213v2）[《Vinogradov’s three primes theorem with almost twin primes》附录 A.1 引理 A.1，第 29–30 页](https://www.utupub.fi/server/api/core/bitstreams/f503d109-dd79-47c9-b71d-c4f15fe9c4fd/content#page=30) 所列的 Iwaniec 线性筛，良分解定义见同文 §6 的 Hypothesis 6.3 前。对非负有限序列 $\mathcal A$，模型为 $Zg(d)/d$，此处 $g$ 在平方自由数上乘法，$g(p)/p=1_{p\nmid N}/(p-1)$。因 $2\mid N$，该值总小于 1，且
\[
 \prod_{z_1\le p<z_2}(1-g(p)/p)^{-1}\le K\,\frac{\log z_2}{\log z_1}
 \qquad(2\le z_1\le z_2)
\]
有绝对常数 $K$，由 Mertens 及 $p>2$ 时与 $1-1/p$ 之比的可和误差得到。引理对 $2\le z\le\sqrt D$、$s=\log D/\log z$ 及充分小的固定 $\theta>0$ 给出
\[
 \sum_{(x,\Pi(z))=1}\mathcal A_x
 \le Z\prod_{p<z}(1-g(p)/p)\big(F(s)+O_K(\theta)\big)
 +\sum_{j<\exp(1/\theta^3)}\ \sum_{d\mid\Pi(z)}\Lambda_j(d)r_d
\]
其中各 $\Lambda_j$ 均为水平 $D$ 的良分解权，$s=2$ 时 $F(2)=e^\gamma$。因此 (C) 恰好足够。显式算主因子，
\[
 \prod_{p<z}(1-g(p)/p)=(1+o(1))\,S e^{-\gamma}/\log z .
\]
未计入的 $p\mid N,\ p\ge z$ 仅影响相对 $O(L/z)$。由于 $x=N-ab\ge N/4>z$，每个真素数都通过此筛，乘上 $L$ 就覆盖 $P(x)$。由 $L/\log z=2/.505=c$，先使 $\theta$ 足够小，再令 $N$ 足够大，得到
\[
 \sum_{a,b}\alpha_b P(N-ab)
 \le (c+\eta/2)S\sum_{a,b}\alpha_b+O_{\eta,E}(NL^{-E}). \tag{D}
\]
右端已补回公因子列和行，左端补回项为零。

对每列选达到 $E_b$ 的区间 $J_b$，零超额可取空集。只需按有限个素数的首尾选择。把素数轴用公用比 $1+L^{-K'}$ 的网格分格，$b$ 轴按比 $1.01$ 分格。每盒只选 $w_b=1$ 且 $J_b$ 包含**整个**素数格的列作为 $\alpha_b=1$。把 $b$ 区间缩到这些列的最小、最大值之间，盒的两端乘积保证整盒都在 $[N/4,3N/4]$。每列遗漏至多两个边界格的真项，合计
\[
 \ll L\sum_b(1+X_b L^{-K'})\ll N^{.999}L+NL^{2-K'} .
\]
补回右端所有遗漏素数只会增大上界。先选 $K'>A+3$，后选 $E$ 支付 $O(L^{K'+2})$ 个盒，即证 (A)。选列过程可依赖全部真实数据，不要求区间端点同列权独立。


## 4　带间距首矩及二点消费

置 $v_b(a)=2a/X_b-1/2\in[0,1]$，令
\[
 f(v)=|\{v'\in[0,1]:\lambda\le |v-v'|\le\mu\}|,\qquad
 J_f=\int_0^1 f(v)\,dv=(1-\lambda)^2-(1-\mu)^2
\]
其中竖线取实长度。此函数非负、至多 1，总变差一致有界，可由四个截断仿射函数相加减表示。对任意实 $t$ 在五带内按同式定义 $I_t,K_t,v_t$。普通素数定理带任意对数幂误差及分部求和给
\[
 \frac1{K_t}\sum_{a\in I_t}f(v_t(a))
 \le (1+O(1/L))J_f+O_E(L^{-E}). \tag{E}
\]
主项为归一化 $da/\log a$ 积分，因 $X_t\ge N^{.001}$，换成归一化长度仅有相对 $O(1/L)$。同式适用于至多两个区间的并的指标，$J_f$ 换成其长度，包括单点时的绝对误差。

现在用[矩形修订稿 §3 的固定阶上下截断及普通最大型 BV](C-rectangle-corrected.zh.md)。所需带权版本为
\[
 \sum_b w_bu_b\sum_{a\in I_b}P(N-ab)f(v_b(a))
 \le S C_N\big[(1+\epsilon)(1+O(1/L))J_f+O_E(L^{-E})\big]. \tag{F}
\]
逐带把原 $J_a^*$ 中的 $u(t)$ 换为 $u(t)f(2at/N-1/2)$。这是非负且总变差一致有界的权，故前缀分部付常数。原上截断 $d\le N^{42\rho+o(1)}$，$a>N^\rho$ 是 $ad$ 中唯一大于 $N^\rho$ 的素因子。因 $ad\le N^{.4984+o(1)}$，普通 BV 的全单位类、全前缀最大误差按这些模数之和为 $O_E(NL^{-E})$。高次幂与 $a\mid N$ 同旧稿可忽略。主项交换素数和与 $t$ 积分后，内部素数和恰受 (E) 控制，故可以同原来**未加权**的 $\int u(t)K_t\,dt$ 比较。每带素数模型上截断和整数模型下截断的相对误差各至多 $10^{-14}$，完整通过率之比为 $S(1+O(L/N^\rho))$，足够由 $1+\epsilon$ 支付。此处固定截断误差乘在 $J_f$ 上，避免窄间距被固定绝对误差淹没。

对第一端固定 $b,a$，允许的 $a'$ 是至多两个区间的并，归一化长度 $f(v_b(a))$。相交的端点只计一次。去掉 $a'=a$ 只会减小真项。用 (A) 的 $\eta/2$ 版本及 (E)，内和至多
\[
 (c+\eta/2)S K_b\big[(1+O(1/L))f(v_b(a))+O_E(L^{-E})\big]+2 E_b ,
\]
这里 $E_b$ 也按 $\eta/2$ 取。乘原权 $w_bu_b P(N-ab)/K_b$ 后，末项求和至多 $2L\sum_{w_b=1} E_b$，因为 $M_b/K_b\le L$。其余用 (F) 及无权首矩 $\sum w_bu_b M_b\le(1+\epsilon)S C_N$。提高各处精度，取 $N$ 足够大使相对 $O(1/L)$ 被 $\eta/2$ 余量吸收，即得 (B)。

## 5　可删范围和确切损失

写 $\Delta=2|a-a'|/X_b$。取 $\eta=.0001$，则 $(c+\eta)(1+\epsilon)<3.961$。由 (B) 得
\[
 \frac{T[0,.000005]+T[.997,1]}{S^2 C_N}
 \le 3.961\big(2\cdot .000005-.000005^2+.003^2\big)+o(1)<.000076.
\]
特别是 $|a-a'|\le X_b L^{-A}$ 或 $|a-a'|\ge X_b(1-L^{-A})/2$ 的两端分别只费 $O_A(L^{-A})$ 和 $O_A(L^{-2A})$ 倍基准，后一式在 (B) 取更高精度。这里真实的第一端只使用一次上筛，间距形状由真实带权首矩贡献。没有把四个素性条件的上筛常数写作小误差。

然而旧稿 (3) 及 Cauchy 已给 $T_N/(S^2C_N)\ge (1-\epsilon)^2-o(1)$，因为普通对角至多为 $L(\min_bK_b)^{-1}\sum w_bu_b M_b$。故上面两端之外的真实中部本来就至少有 $.99992$ 倍基准。全带本轮只把上限压到约 $3.960397$ 倍，扣除目标 $1.0001$ 后仍允许约 $2.96030$ 倍基准的超额，量级 $S^2N/\log N$。

可以精确看出哪一步丢掉了它。按 $w_bu_bK_b/C_N$ 取列概率，列密度 $r_b=M_b/(S K_b)$。本轮用到的首矩、滑动区间上限以及三角间距的形状本身，允许抽象列在概率 $1/c$ 上取均匀密度 $c$，其余取 0。平均为 1，二阶为 $c$，间距上界恰好达到 $c J_f$。这只是对所用不等式强度的检验，未声称它来自真素数。损失来自上筛的 $F(2)$ 与可用模数水平，只靠保留第一端并对第二端作这种非负覆盖，即使形式上把水平换成 $D=N$，此算法仍给 2。需要真实列间的浓度控制或同列两端的抵消，当前试验未提供。
