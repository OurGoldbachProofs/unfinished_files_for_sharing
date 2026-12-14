RIGOROUS_PARTIAL_RESULT（工具席纸证候选，待独审；局部验收仍未通过）

# R111 工具猎手：双素标任意选行的总超额上界，及原正整除线的截顶投影

固定 \(h=+2\)。以下证明对另一个固定 \(h=-2\) 可单独重复，不能把两向当一份样本。原题、权与归一分别按 [z.7 (1)–(5)](../lead/diagonal.md) D4BFBB25、[R97r §2](../lead/smooth.md) 6338170A、[L45](../literature/projection.md) B609D473。这里给的是同样本的**上界和可证伪标准**，不是下筛出三素，不是缩小全局 \(M\) 价。

## 一、精确输入和结论

\(P=1_{\mathbb P}, L=\log X,\ \mathfrak S=2\prod_{\ell>2}(1-(\ell-1)^{-2}), H=\mathfrak S X/L^2,\ x_d=\log_Xd,\ a=.206,\ b=.2499\)。取所有真素对 \(p<q,\ x=x_p>a,\ y=x_q,\ x+y\le2b\)，\(t=1-x-y\)。用原 \(G=1-f,\ W=2G(x)^2+2(G(x)+G(y)-G(x+y))^2,\ T_t(u)=\sum_{d\mid u}\mu(d)(1-x_d/t)\psi(x_d)\)，\(\psi\) 原样，固定支撑 \(|v|<.0001\)，近零为 1。定义
\[
 i_{pq}=\frac{W}{pq\,t},\qquad
 v_{pq}=\frac W H\sum_{X<pqr\le2X}P(r)P(pqr+h),\qquad
 d_{pq}=\frac W H\sum_{\substack{X<pqu\le2X\\u\ \mathrm{合数}}}P(pqu+h)T_t(u).
\]
合数余商含小因子和重素；p 不预设最小。令 \(V=\sum v_{pq}=[V_3^T],\ \mathcal C_X=\sum d_{pq}\)，\(Z_p\) 正是 z.7 (3) 上的原投影；\(r_\pm=\max(\pm r,0)\)。令
\[
 E^\pm_X=\sum_p\frac1p\left(\frac{pZ_p}{H}\right)_\pm^2,\quad
 i(x)=\int_x^{2b-x}\frac{W(x,y)}{y(1-x-y)}\,dy,\quad
 d\omega=dx/x,\quad I=\int_a^b i\,d\omega,\quad J=\int_a^b i^2\,d\omega .
\]
\(E^+\) 即原 \(\mathcal E\)。对原真样本有以下候选界：
\[
 \boxed{\sum_{p,q}(v_{pq}-4i_{pq})_+=o(1),\qquad
 \sum_{p,q}\big\{(d_{pq}-i_{pq})_++(-d_{pq}-3i_{pq})_+\big\}=o(1).}       \tag{A}
\]
这个上包允许看完数据后挑任意**标签对**，不是固定盒平均，也不是逐对无例外。
\[
 \boxed{E^+_X+E^-_X/9\le J+o(1),\qquad
 .075\, V^{3/2}+o(1)\le J-E^+_X\le .572 V+o(1).}                    \tag{B}
\]
旧网格有向价 \(.00702908<J<.00711433\)。所以在**任一同 X 子列**上 \(V\to0\) 当且仅当 \(E^+_X\to J\)。这把 z.7 (5) 的必要下限 \(>.005733\) 升为确定的饱和极限。单独 \(E^+\le J+o(1)\) 只需短 BV 与 \(v_{pq}\ge0\)，不能算成长模突破。

下列为**尚未成立**的充分输入：
\[
 \boxed{\limsup_X (E^+_X-.007 E^-_X)\le .00000198112
 \quad\Longrightarrow\quad \limsup_X\mathcal C_X<.000618 .}         \tag{C}
\]
若不用负能量，单测 \(E^+\) 同样足够，比原 .00000196 略宽。即使满足 (C)，也只过 z.7 局部门。若只要求局部三、四素配对严格负，仍用旧下差 \(>.00061847149\)，右边可改为 \(<.00061847149\)、左边阈值改为 .00000198415。无条件 \(E^+\) 上帽比 (C) 仍大三千多倍。

## 二、工具 1：Fouvry–Tenenbaum 短积卷积 + 对右端上平方

**源与适配。** [Fouvry–Tenenbaum, arXiv:2004.04766v4, Lemma 4.10, (4.15), PDF p.18](https://arxiv.org/pdf/2004.04766v4#page=18)，见 [Definition 1.4 (SW)](https://arxiv.org/pdf/2004.04766v4#page=7) 及 [§4.3 (4.7) 以下的短积定义](https://arxiv.org/pdf/2004.04766v4#page=16)。该引理对 \(m\sim M,r\sim N\) 的除数有界两系数，只要求第二列满足 SW，给对互素模的最大余类误差绝对值之和 \(\ll_A MN/\log^A(MN)\)，允许共同的 \(u_0<mr\le v_0\)。取 \(D=2,\ K=2,\ \epsilon=1/2\)，只用**固定幂余量**的模 \(d\le X^{1/2-2\eta}\)，不用引理中对数指数 A、B 的排印差异。

对任意一套 \(\mathcal A_X\) 素对（包括事后按真实素数计数选取），给 \(m=pq\) 赋 \(\alpha_m=W1_{\mathcal A_X}/C_0\)，其余 0；\(C_0\ge\sup W\) 固定。\(p<q\) 使 \(m\) 唯一反拆。给 r 赋 \(\beta_r=P(r)\)，**不**把 \(P(mr+h)\) 吸入 r 系数。素数 SW 给 Definition 1.4，因删 \((r,e)>1\) 至多付 \(O(\tau(e))\) 且 \(\|\beta\|_N\sqrt N\asymp N/\sqrt{\log N}\)，先多取对数节约。每个相关 dyad 均有 \(M\gg X^{.412}, N\gg X^{.5002}, MN\asymp X\)，故两轴满足长度要求；联合区间 \((X,2X]\) 正是短积参数。所有 \(O(L^2)\) 个 dyad 一并吸收。\(d\) 奇，余类 \(-h\) 互素。恢复 \(C_0\) 后，记 \(B_{\mathcal A}=\sum_{\mathcal A}\sum_{r:X<pqr\le2X} WP(r)\)，同一权和记号下
\[
 \sum_{d\le X^{1/2-2\eta},\ d\ {\rm odd}}
 \left|\sum_{\mathcal A,r}^{*} W P(r)
 \left(1_{d\mid pqr+h}-\frac{1_{(pqr,d)=1}}{\phi(d)}\right)\right|
 \ll_{A,\eta} XL^{-A}.                                             \tag{1}
\]
星号只表示原积区间。这是控制后面平方的**误差**，不是宣称 \(\beta_r\) 可任换为与 m 联动的素数对。

**上平方和主项。** 取固定 \(0<\eta<.01,\ z=X^{1/4-\eta}\)，仅奇方自由 \(s\le z\)。写 \(g(s)=1/\phi(s),\ w(s)=\prod_{\ell\mid s}(\ell-2)^{-1}\)，\(\mathcal G=\sum w(s)\)。置
\[
 \lambda_e=\frac{\mu(e)}{\mathcal G\,g(e)}\sum_{s\le z:e\mid s} w(s)
\]
（同一奇方自由范围）。有 \(\lambda_1=1,\ |\lambda_e|\le w(e)/g(e)\le\tau(e)\)。对 \(pqr+h\) 真素，\((\sum_{e\mid pqr+h}\lambda_e)^2=1\)；其余非负，故只给上包。用
\(g([e,e'])=g(e)g(e')\sum_{s\mid(e,e')}1/w(s)\)，及
\(\sum_{e:s\mid e}\lambda_e g(e)=\mu(s)w(s)/\mathcal G\)（交换倍数和），主二次型恰 \(1/\mathcal G\)。又
\[
 \prod_{\ell>2}\left(1+\frac{\ell^{-s}}{\ell-2}\right)
   =\zeta(1+s)\,(1-2^{-1-s})
    \prod_{\ell>2}(1-\ell^{-1-s})(1+\ell^{-s}/(\ell-2)).
\]
右侧去 ζ 后的乘子系数有小正幂绝对矩（一次与二次项 \(O(\ell^{-2})\)），零点自变量 \(s=0\) 的乘子值 \(1/\mathfrak S\)。卷积调和和得 \(\mathcal G=(\log z)/\mathfrak S+O(1)\)。

**余项。** 展开后的 \([e,e']=d\le z^2\) 系数 \(\ll\tau(d)^4\)。每个 \(pqr\) 只有一种合法分解（r 大于平方根），故 (1) 的单模绝对差 \(\ll X\tau(d)/d\)。Cauchy 与固定除数矩令加权余差仍 \(o(H)\)。模型中删去互素条件的总绝对损失 \(\ll XL^{O(1)} X^{-.206}=o(H)\)：对每个 \(pqr\) 只有三枚可能共素 \(\ell>X^{.206}\)，\(\sum_{\ell\mid d,\ d\le z^2}\tau(d)^4/\phi(d)\ll L^{O(1)}/\ell\)。于是
\[
 \sum_{\mathcal A} v_{pq}\le B_{\mathcal A}/(H\mathcal G)+o(1)
  =\frac1{1/4-\eta}\sum_{\mathcal A}i_{pq}+o(1).
\]
末式由 r 的普通 PNT 在 \(X/(pq)\ge X^{.5002}\) 上一致，\(\sum_{p,q}1/(pq)=O(1)\)。挑 \(\mathcal A_X=\{v_{pq}>4i_{pq}\}\)；先 X 趋无穷，再 \(\eta\downarrow0\)。全过程无逐对单独支付 (1)。这证明 (A) 第一项。

**接回签值。** 沿 z.7 §1，去合数限制后 \(d_{pq}+v_{pq}\) 展成模 \(pqd\le X^{.4999}\) 的普通真素 BV（此处 d 是原 \(T_t\) 内模，不是上一式的平方模）。模唯一拆回 p,q,d，\(W,F_t\) 有界；其模型 \(\sum_{d\ {\rm odd}}\mu(d) F_t(x_d)/\phi(d)=\mathfrak S/(tL)+o(1/L)\) 对 t 一致。故事实上可在**每对内先求和**后收绝对：
\[
 \sum_{p,q}|d_{pq}+v_{pq}-i_{pq}|=o(1).                           \tag{2}
\]
用 \(\phi(pq)\) 换 \(pq\) 的总价 \(o(1)\)。这里没有在 d 的模型有号和上擅自取绝对。(2) 与 \(v\ge0\)、(A) 第一项给第二项。**首次失配**：反向使用上平方不成立。若想直接将 \(P(mr+h)\) 塞回 SW 系数，\(\beta_r\) 将依 m 变化，(1) 已不适用；(1) 未给真 \(v\) 的正下界。

## 三、原正线能量的实际上价和饱和

记 \(v_p=p\sum_q v_{pq}\)，\(i_p=i(x_p)\)。按 Mertens 部分求和，\(p\sum_q i_{pq}=i_p+o(1)\) 对所有 p 一致：y 在固定紧区且 \(y,t\) 离 0，核有一致有界变差，含动端。z.7 §2 的正交恒等式和已付误差给
\[
 \sum_p\frac1p\left|\frac{pZ_p}{H}-(i_p-v_p)\right|=o(1),\quad
 \sum_p\frac1p(v_p-4i_p)_+=o(1).                                   \tag{3}
\]
前一式只用 (2) 与 \(Z_p/H-\sum_q d_{pq}\) 的边际 \(L^1\) 价，不用 L45 的补空间控制。又 \(p|Z_p|/H\ll1\) 由 z.7 §2，\(v_p\ll1\) 由固定 p,q 的真两根上筛 \(r,pqr+h\)（\(X/(pq)\ge X^{.5002}\)，根数修正有界）再求 q 的素调和和。故有界域上的 Lipschitz 操作可在 (3) 下转移；尤其可将 \(v_p\) 剪为 \(v'_p=\min(v_p,4i_p)\)，使 (3) 仍真且 \(V=\sum v'_p/p+o(1)\)。对 \(i\ge0,\ 0\le v\le4i\) 有
\[
 (i-v)_+^2+(i-v)_-^2/9\le i^2,\qquad
 iv/4\le i^2-(i-v)_+^2\le2iv.                                      \tag{4}
\]
由 Mertens，\(\sum i_p^2/p=J+o(1)\)。这给 (B) 第一式；旧格 \(i\le.286\) 给第二式的上侧。

下侧利用 \(G(x)\ge x/.48\)（凹性，端值 0,1），\(y\le.2938,\ t\le.588\)，故
\(i(x)\ge 4(a/.48)^2(b-x)/(.2938\cdot.588)\ge4(b-x)\)。
对 \(0\le s\le.286\)，
\[
 \sum_{i_p\le s}v'_p/p\le4s\sum_{x_p\ge b-s/4}1/p\le s^2/a+o(1)
\]
末端在 \([a,b]\) 内截断，误差一致。于是 \(\sum i_p v'_p/p\ge\int_0^\infty(V-s^2/a)_+ds+o(1)=\tfrac23\sqrt a\,V^{3/2}+o(1)\)，因 \(\sqrt{aV}<.286\) 最终成立（\(V\le4\cdot.286\log(b/a)+o(1)\)）。(4) 即得 .075。此方向是饱和判据，不是从无条件上帽反推严格不饱和。

## 四、工具 2：Hilbert 投影和有上限的均方最小值

**源。** [Mathlib 52aa05ef...，Projection/Minimal.lean L143–146，blob 9f2e3a6a7c74b4a104667930002011e6db6f616c](https://github.com/leanprover-community/mathlib4/blob/52aa05ef6593d24ba15f7b297b0d20ca83bafcc4/Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean#L143-L146)，命题 norm_eq_iInf_iff_real_inner_le_zero：实内积空间凸集内候选点为最近点，当且仅当所有可行方向与“原点减候选点”的内积非正。这里只读源码，未运行 Lean。算法背景 [Wang–Lu, arXiv:1503.01002v1, §2](https://arxiv.org/pdf/1503.01002v1#page=2) 处理等上限、无权情形，并非这里的非齐次权版本。

**真实代入。** 用有限实内积 \(\langle z,w\rangle=\sum z_pw_p/p\)，或极限实 \(L^2(d\omega)\)。令 \(0\le w_p\le i_p,\ \sum w_p/p\ge m\)，\(0<m<\sum i_p/p\)。投影 0 的候选 \(h_p=\min(k,i_p)\)，选 \(k\) 使均值等于 m。连续性给存在，且
\(\langle h,w-h\rangle=k\langle1,w-h\rangle+\langle h-k,w-h\rangle\ge0\)：截顶处 \(w-h\le0\)。故是最优，且额外代价至少 \(\|w-h\|^2\)。这里 \(w=(i_p-v'_p)_+\) 可用 (3) 接回原线，非真标签的拟合替换。去掉容量上限只回到 Cauchy；上限截断确在靠近 b 的正测度区发生。

为给固定有理验收，无须数值解 k。取 \(k=.00321\)，\(z=i-v\in[-3i,i],\ 0\le i\le.286\)。逐行有
\[
 z_+^2-.007 z_-^2\ \ge\ 2kz-k^2+(k-i)_+^2 .                        \tag{5}
\]
对 \(z\ge0\) 用 \((k-z)^2\ge(k-i)_+^2\)；对 \(z<0\) 用 \(.007 z_-\le .007\cdot3\cdot.286<2k\) 与 \((k-i)_+^2\le k^2\)。若不用 (A) 第一式，直接去掉 .007 退项仍成立。近端 \(x\ge.249\) 有 \(G(x+y)=1\)、\(G(x)\le G(.25)<.561,\ 0\le G(x)+G(y)-1\le2G(.25)-1<.122\)（凹性及单调，\(G(.249)>.55\)）。从而 \(i(x)\le10.6(b-x)\)。在 \(b-k/10.6\ge.249\) 至 b 积分，(3)、(5) 给
\[
 E^+_X-.007 E^-_X\ge 2k\mathcal C_X-k^2\log(b/a)+\frac{k^3}{3b\cdot10.6}+o(1). \tag{6}
\]
把 \(\mathcal C_X\) 换作 .000618 后，右边常数 \(>.000001981128039899\)，而不截顶的精确 Cauchy 仅至 \(.000618^2/\log(b/a)<.000001976989177638\)。这就证明 (C)。改取 .00061847149 时右常数 \(>.000001984155005699\)。**首次失配**：投影优化的是给定均值的能量**下限**，并不能给真素行的额外能量上限。取 \(v=0,d=i\) 仍满足容量与 (4)–(6)，可与 z.7 §3 的全偶形状反测比较；这只是同一批不等式允许的抽象数据，并非整数反例。

## 五、复算、来源去重、删除检验

[tools111.py](tools111.py) SHA-256 1B4A7648B60F4A4FA98786820EDD1E2119518CEC2E8432A38DA40E83F879DD21；项目根命令 py -3 -B round97/brainstorm-r111/tools111.py。脚本核 z.7、L45、LD65、LD52 散列。旧格 \(N=10^4,\ l_i,h_i\) 同 z.7 §4（\(10^{-10}\) 单位）。固定 p 格 i，q 下矩形 \(j\ge i+1,\ i+j+2\le4998\)，上矩形 \(j\ge i,\ i+j<4998\)。下包 W 用 \(l_i\) 和 \((l_i+l_j-h_{i+j+2})_+\)；上包用 \(h_{i+1}\) 和两端绝对值之大。乘相应分母包 \(N/((j+1)(N-i-j))\)、\(N/(j(N-i-j-2))\)，每格向下/上舍至 \(10^{-18}\)，先按 i 聚合，再平方，分别乘 \(1/(i+1),1/i\) 后再外舍。439 个 i，192282/193160 个 q 矩形；峰上限 285635653939032836，J 两端 7029083594985471 / 7114325999055896，均以 \(10^{-18}\) 为单位。10100 个标量点只检代数，不认证解析估计。最初自检零值用 Python 整数 /9 产生浮点，已改用分数，以上散列是通过版本。

只对两个工具做本轮回代。以下是读到的近邻及其第一断点，不报独立进展；版本锁定不代表实时最新：
- 原项目 [R86–87 试用账](../../round86/literature/shared-tool-guide.zh.md)、[R97 社区 41 项](../repository/audit41/41.zh.md)、[L49 交接](../literature/seal49.zh.md)；未用 L49 候选数。FT 原文先前只检到 R12 对 p.15 的 SW 引用，此处新取 Lemma 4.10，不把同一结果重复算两个来源。
- [OpenAI/math 0a7d702b，原文 L8–10、L30–41](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/01-introduction.tex#L30-L41)，blob 79950676：对象 \(p-1\)，固定 k、有界连续测试的弱极限，既不是本偏移也不给 \(H\) 级误差。项目 [R57](../../round57/lead/partition.md) 的定量耦合也不足以分离 \(1/L\) 的事件。
- [Goldbach 社区 eb83616f，TwoWitnessSelbergTransfer L471–494](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/TwoWitnessSelbergTransfer.lean#L471-L494)，blob 5493205e：同一整数上的两见证、平方及 \(C/n\) 模型，非此处先并 \(pq\) 再用 \(-h\) 余类 \(1/\phi(d)\)；没有直接搬其主项。
- [OurGoldbachProofs 66d7489e，RCI L35–40](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/conditional-reductions/11-rci-hardness-implies-goldbach-and-hl/lean/ConservationBridge.lean#L35-L40)，blob 9d8b62f9：严格 advantage 假设已在输入，不提供有号偏差界。
- [Hughes v1 Thm 12](https://arxiv.org/html/2612.15815v1#S1)、[Thm 36](https://arxiv.org/html/2612.15815v1#S10) 的乘数来自指定小素带；正要区分的 \(pqr\) 全素行一枚也没有；\(a=1\) 不是受控的特殊值。[Pascadi v2 Prop.4.4](https://arxiv.org/html/2505.00653v2#S4) 能接受分槽模权，非本轮任意两标 + 任意单模余差的绝对总和定理；不把 R76c 的定盒常数 3.243310 当逐对常数。
- 删除 FT 后，(A) 的第二侧 \(-3i\)、(B) 中 \(E^-/9\) 及显式饱和速率的这一证法、(C) 中负能量折减不再有据；\(E^+\le J+o(1)\) 和正部单独截顶仍在。删除投影这一步，(A)–(B) 留存，(C) 退为普通 Cauchy 线。投影的专门情形在 §四已自证，不依赖 Lean 内核。所有数值只对应局部门，无论文优先权或全局新上界主张。
