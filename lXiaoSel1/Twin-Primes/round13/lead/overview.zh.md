# 第十三轮交接：两个合数端的严格等式、古籍、00/03 与剩余的符号

**结论：没有得到孪生素数定理。** 这里说的通过，是固定稿件及参数的纸面交叉复核。没有启动本题的 Lean 形式化，没有把第三方上游全部重新编译，也不作优先权判断。以下不同等式是同一个未知量的不同表示，不能相加当成多次净收益。

记 \(L=\log X,\ n=m+2,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\)。固定 \(V\ge0\) 为支撑于 \((1,2)\) 的光滑函数且积分为 1，\(B_V=\sum_mV(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\)。

## 一、固定差二：两端均只剩奇数个素因子的合数

首读 [中央互补截断](central-odd.md)（仓库、文献两席非作者复核）。华罗庚 1989 年 GL-T0022 第 1–2 页 (1.1),(1.3)–(1.5) 给不带对数的有限容斥起点；潘承洞 1982 年 GL-A0036 第 555–560 页 (5)–(7),(14)–(17) 让两个坐标的余项在固定目标下相乘。我们重新选了权和差 2 的约束。两篇都不是此命题的现成证明。[原文辨析及另一组平滑权](../sieve/hua-pan.md) 与 [例算](../sieve/historical_check.py) 另存；不照搬华 (1.14) 的 N 或潘第 558 页受限卷积的底行符号。

在每一端取平滑非增 \(W(x)+W(-x)=1\)，\(x\ge c\) 时为零，\(0<c<(\log2)/4\)，令
\[
 A(j)=\mu^2(j)\sum_{d\mid j}\mu(d)W(\log(d/\sqrt j)).
\]
令 \(\mathcal C\) 为无平方因子的奇合数，其中 \(\Omega(j)=3,5,7,\ldots\)，最大素因子小于 \(e^c\sqrt j\)。则
\[
 B_V=\sum_{m,m+2\in\mathcal C}V(m/X)A(m)A(m+2)+o(H).
\]
这不是拿平均差值代替 2。互补除数配对使偶数层逐点为零；三个素因子时 \(A\in[-2,0]\)，所以三对三非负，负项至少一端有五个或更多素因子。以 \(c=.01\) 为例，355/357 两权 0、−2，663/665 两权 −2、−2，33495/33497 两权 +2、−2。后两对分别贡献 +4 与 −4（未乘 V）。单素混合项用 BFI I 第 250 页共同端点绝对估计，双截断项用 Bettin–Chandee 定理 1，非零频幂次 .975。该和与早先 \(H+\mathcal R^\dagger/L^2\) 只在**总量**上相差 \(o(H)\)，不是原式以外的正项。

[增强版](central-odd-rough.md) 把两端最小因子再限制到 \(>\exp(L^\gamma)\)，过渡宽度降为 \(cL^{-\eta}\)，\(0<\gamma,\ 0\le\eta,\ 3\gamma+\eta<1\)。依赖 Maynard I 第 4 页 Theorem A 所述 BFI II/III 绝对估计。具体如 \(\gamma=1/4,\eta=1/5\)。这并非最小因子达到固定幂，也没证明总正部强过负部。

## 二、高导子带：哪些零点真的还在

[Turán 1967 原扫描对读及整数差二复推](../correlation/turan-window.md)，第 2–4 节红队复核，第 5 节文献席复核。第 65 页 (1.11) 的 B 和末端对数不能单独照印；按第 84–88 页固定 D 公式重新推导，D=2。小导子用整组 BV，不是每个角色取绝对值。结合 Ostmann 对应的零密度输入、对称性和截高后，仍须控制
\[
 f>\sqrt N/(\log N)^B,\quad .37<\Re\rho<.74,\quad
 |\Im\rho|\le(\log N)^{7/4},\quad
 \operatorname{ord}\chi>\log N/(5\log\log N).
\]
即使另给 GRH，仍需复角色相位相消。原始模 k 的尾和本原导子 f 的尾不是一个命题。[高导子 Euler 重排](../correlation/turan-euler.md) 是后续稿，用 Hughes 定理 12，单独核验，不将其结果算进首版。

## 三、两套仓库的实际依赖与可用范围

固定 [OurGoldbachProofs/anon-manuscript ffde79a](https://github.com/OurGoldbachProofs/anon-manuscript/tree/ffde79a89b96c8f37aa0bcf49f5bcbf573722112) 与 [OpenAI/math 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)。487 路径清单、Lean 声明索引、论文索引、目录分母 是机器层。00 有 378 个 Lean 路径，08–10 在中间工具区合 23 个，11 有 6 个；01–07、12 不是该仓中的 Lean 证明。目录覆盖不等于 487 项全部独立验证。

* **00 源码。** [实际量词、声明、行号](../repository/rough-moving-audit.md) 和 七个 007 证明块比对。UnconditionalMain.lean:25–36 的一般一有界乘性输入可变；:93–103 的移动 \(\mu,\lambda\) 与 :105–118 的双粗版要分开。后者限制 \(z\le\exp(L^{c_z})\)，分母为 \(\ell(\log z)^2 L^c\)，不是 \(\ell L^2 L^c\)。图分支指向移植进来的 wordwise trace、deleted envelope、truncated site weight，MRT 端用到实际 OAI 输入，不能称为完全独立复证。七处中六处去空白注释后同文，一处局部变量改名。
* **00 的纸面推论。** [三圆与复合标记](../red/00-composite-tags.md)（相关、筛席复核）可保留真差 2、双亚幂粗、增阶标签和一侧自由余函数。[小互补轴与素幂总变差](../repository/small-complement-elliott.md)（文献席复核）允许整行取绝对值，标记侧仍少一完整大对数。不是任意联合系数下的个体行估计。
* **03 是论文而非 Lean。** [03 全带交集](../repository/all-band-intersection.md) 和 [全带单侧及其合并](../literature/03-all-band-prime-strip.md) 已相互非作者复查，须分别接受 03 (T)、Hughes v1 定理 12 第二式等上游。写 \(m=Bd,\ m+2=Qe\)，重心双长项带 \(\mu(d)\mu(e)\log B\log Q\)。沿用 \(D=\sqrt X\exp(-L^{.1})\) 原分解，可在**原有号和**中删除 \(\min(B,Q)\le\exp(2L^{.1}-(\log L)^2)\)，总误差 \(O_\epsilon(XL^{-.4+\epsilon})\)，交集单计。若另改为 \(D=\sqrt X\exp(-L^a)\) 则可删除该新分解的两短条带 \(\min(B,Q)\le\exp(L^a)\)，任意固定 \(0<a<1/2\)。另在小矩形中，真素幂 Q 行可取绝对值：当 \(B\le e^{L^{.1}},Q=p^j\le e^{L^{.89}}\) 时，双对数仍有 \(XL^{-.01+\epsilon}\) 界，但所有 Q 共用同一 B 系数。不能把交集再从并集中扣掉。

## 四、独立检验与仍缺的符号

[Rosser 首个失败偶串](../sieve/rosser-sign.md) 与 [有理复算](../sieve/rosser_check.py) 使用另一套权。小粗阈值 \(X^{1/500000}\)，深度 \(X^{.531}\)。依赖 Pascadi 预印本 (4.11) 及 BFI 等输入，主项 \(2G-G^2>.686\)，不利混合项一端必须是真实 \(X^{.25}\) 粗的二素或三素积，另一端有一个见证串。长度大于 40 的串的两向上限小于 .064；余下相应带符号差不超过 .622 是**未证的充分条件**。这和中央互补式不能相加。

[连续模型](../red/cycle-witness.md) 和 [加强稿](../red/cycle-cap.md) 故意改变配对律，说明只读低总指数素因子投影的局限，不是整数反例。[精确 Bernstein 证书](../red/cycle_bernstein.py) 仅检查模型系数。研究中的真正缺口是在固定差 2 上确定正负配对的净量，特别是两互补轴都按 X 的固定正次幂增长时。下一步继续在固定差 2 做有符号检验；[社区拆题规划](../../community/batch01/PLAN.zh.md) 独立，未把未证命题当作可交付的证明任务。
