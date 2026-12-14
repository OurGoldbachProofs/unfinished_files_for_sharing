# R97r-U · 全身份与输出形状的联合误差：只给低档例外一次总价

**目标与限制。** 固定 \(h=\pm2\) 之一，沿用 [S §§1–3](shapes.md) 的全输出格 \(f_\lambda\)、\(C_\lambda=L\sum f_\lambda/X\)，其定义在 \(X<m\le2X\)，\(m=n+h\)，端部至多常数个整数一律用除数幂吸收。取 \(0<\nu\le.165\) 固定，保留平方自由、\(P^-(m)>X^\nu\) 的有序素因子**全部指数**，可任用共用的至多 \(L^D\) 个切点，\(L=\log X\)。不将此结论换成 [T](joint-tag.md) 的**逐枚**大素标签。输入仍是 [LD54 §§1–2](../long-divisors/complete-marks.md) 的非负除数包 \(W_t\) 与商标集合 \(S_t(n)\)，但不要求稀层的相对误差。新输入是 [LD57 §§1–3](../long-divisors/nested.md) 的正、嵌套例外，以下给出转用。非外部结果的原文陈述。

## 1. 总价及可用范围

为免误解，\(X<n\le2X\) 只计奇 n，
\[
 \langle U,f\rangle=\frac{L}{X}\sum_n U(n)f(n+h),\qquad
 W_t=\sum_{d\mid n} w_{t,d}\ge0,\quad d\ {\rm odd},\quad d\le X^{1/2+c},\quad
 \sum_t |w_{t,d}|\ll \tau(d)^{B_0}.
\]
W 的非负性是逐行、逐奇整数。每 t 的候选集合 \(\mathcal P_t\) 是不除该行任何非零项模数 d 的奇素子集，\(p\le X^c\)；\(S_t(n)=\{p\in\mathcal P_t:p\mid n\}\)，\(\pi_t\) 为独立基准，每点命中率 \(1/(p-1)\)。记 \(M_t=\sum_d w_{t,d}/\phi(d),\ A=\sum_t|M_t|,\ V=\sum_t W_t,\ P=1_{\mathbb P}\)。对固定充分小的 \(c>0\)，
\[
 \boxed{\displaystyle
 \sum_{t,S,\lambda}\left|
 \langle W_t1_{S_t(n)=S},f_\lambda\rangle-M_t\pi_t(S)C_\lambda\right|
 \ll_\nu c^2 A+
       \left|\langle V,P\rangle-M(V)\right|+O_{B,c,\nu,D,B_0}(L^{-B}) .}       \tag{1}
\]
任取固定 \(B>0\)。主项常数不因身份数和格数增加。右侧第二项是**整包真素误差**，未知它时不能据本式一律声称二次。例如若仅知每模支撑至 \(1/2+c\)，[LD56](../long-divisors/true-prime.md) 的直接费用仍是一阶。若原 \(V\) 支撑至 \(X^{1/2+o(1)}\)，以 LD56 (1) 在固定 \(\delta=c^2\) 下先令 X 充分大，可立刻并入二次项。也可单独使用任一真实总价公式。

## 2. 在嵌套支撑上换同一个基

在 LD57 的参数范围（再令 \(10\Delta<\nu\)）以
\[
   F_\Delta=P+6E_{4,\Delta}+36E_{5,\Delta}+150E_{6,\Delta}
\]
记其实际分布序列。把 S §3 的方案中“墙外四、五、六素”改成“\(E_{j,\Delta}\) **之外**的四、五、六素”。即保留 S 的两、三块表达式及一素的 LD56 三自由轴基；凡在例外内不作纠正，例外外纠正成目标读数。最小指数 \(\le.165\) 的单短真素轴同 S；有重数者可取原值零，因为余量在初始粗轴上省幂。所得表记 \(f_{\lambda,\Delta}\)，对应普通主价 \(C_{\lambda,\Delta}\)。有两条性质：

* 对任意多行 \(U_j\)（不要求非负），奇模 \(\le X^{1/2+\Delta}\)，逐 d 的全部系数绝对和 \(\ll\tau(d)^{O(1)}\)，
\[
 \sum_{j,\lambda}|\langle U_j,f_{\lambda,\Delta}\rangle
                    -M(U_j)C_{\lambda,\Delta}|\ll_{\Delta,B,\ldots} L^{-B}.     \tag{2}
\]
这是 S 的三自由轴分布加 LD57 §2 的各形状外格分布，后者在每个常数秩上只加有限条线性比较（切点可动）。令 \(B\) 先增大以覆盖 \(L^{O_{\nu,D}(1)}\) 个标签，跨边支撑按 S §2 的原轴调和价，逐模支撑总量按 S §3。新的 \(F_\Delta\) 本身可用 LD57 (2)。
* 逐个整数，\(\Delta'\le\Delta\) 时
\[
 \begin{split}
 \sum_\lambda |f_{\lambda,\Delta}-f_\lambda|&\ll F_\Delta-P,\\
 \sum_\lambda |f_{\lambda,\Delta}-f_{\lambda,\Delta'}|
                                      &\ll F_\Delta-F_{\Delta'} .             \tag{3}
 \end{split}
\]
原因是同一 m 在例外内读的**原基**与 \(\Delta\) 无关，最多六枚因子只有常数个有序分组；从例外转出后也是同一个真标签。普通平均的同式给两行 \(O(\Delta^2)+o_X(1)\)，在第一行与第二行的频率极限分别由 LD57 (1) 用于 \(F_\Delta-P\) 和嵌套差。下文处理固定有限宽度表时均取 X 充分大，普通价记作 \(O(\Delta^2)\)。尤其 \(\sum_\lambda |C_{\lambda,\Delta}|\ll_\nu1\)。

## 3. 后续各档只付阶乘小的正包

取足够小固定 \(\xi>0\)，使 \(10\xi\) 可用作 §2 宽度，\(c<\xi/10,\ J=\lfloor\xi/c\rfloor\)。按 LD54，用
\[
 Q(S)=\sum_{p\in S}\log_Xp,\quad i=\lfloor Q(S)/c\rfloor,\quad
                    \Delta_{im}=(i+4m+8)c .
\]
先限 \(Q(S)\le\xi\)，\(1\le m\le J\)。用 \(I=1_{S_t(n)=S}\)，在命中积 r 外对“余标全不中”作 LD54 的偶阶上包 \(H_m=1_{r\mid n}A_m\)、余包 \(B'_m=1_{r\mid n}B_m\)。于是
\[
 0\le H_m-I\le B'_m,\qquad
 0\le {\bf E}_{\pi_t}B'_m\le b_m\pi_t(S),\quad b_m\le(C/m)^{2m}.
\]
上述包自身支撑至 \(X^{Q(S)+(4m+6)c}\)。各项乘 \(W_t\) 后同 i,m 合并时逐模绝对系数和仍为除数幂（给定 r 唯一决定 S）。对仅含本行标签的方自由除数多项式 T，有 \(M(W_tT)=M_t{\bf E}_{\pi_t}T\)。

以下暂写 \(f_m=f_{\lambda,\Delta_{im}}\)，不是改变同一目标 f。恒等式为
\[
 \begin{split}
 I f_\lambda
  ={}&H_1f_1+\sum_{m=2}^J(H_m-H_{m-1})f_m\\
     &+(I-H_J)f_J
       -\sum_{m=2}^J (I-H_{m-1})(f_m-f_{m-1})
       + I(f_\lambda-f_1).                                          \tag{4}
 \end{split}
\]
在模型端把 \(I,H\) 取独立期望，f 取相应普通主价，同式仍成立。两端第一行由 (2) 配平，损失任意对数幂。第二行首项用 \(W_t B'_J\) 收：\(\sum_\lambda |f_J|\ll1_{P^-(m_{\rm out})>X^\nu}\)，其中 \(m_{\rm out}=n+h\)，上标 J 是所用宽度的编号。此粗指示对非负包的实际价 \(\ll_\nu |M|+O_B(L^{-B})\)，用 S (1) 对全部格求和，粗重素省幂。故总价 \(\ll_\nu b_J A\)，以下同样略去任意对数余。

中间和按 (3) 收真实包
\[
                W_t B'_{m-1}(F_{\Delta_{im}}-F_{\Delta_{i,m-1}}).
\]
输入支持在**前档**以内，故两项都可用 LD57 (2)，以 \(O(\Delta_{im}^2)b_{m-1}|M_t|\pi_t(S)\) 付；模型端亦同。总和 \(\ll c^2 A\)，因为 \({\bf E}_{\pi_t}(1+Q/c)^2\ll1\)（LD54 (3) 取 \(s=1\)，这里不限层），且 \(\sum (m+1)^2b_{m-1}<\infty\)。没有将展开的单项绝对值充作阶乘小余包。

## 4. 第一个例外：按同一个真总价付底，再按四次短矩付升宽

模型端的 \(I(f_\lambda-f_1)\) 已由 \({\bf E}(1+Q/c)^2\) 结清。真端由 (3)，对每行的每个实 n 只有唯一精确 S；因此先用共同的 \(F_{12c}-P\)，再在 \(i\ge1\) 上付 \(F_{\Delta_{i1}}-F_{12c}\)。**前一项全表只付一次**
\[
 \langle V,F_{12c}-P\rangle
 \ll c^2 A+|\langle V,P\rangle-M(V)|+O_B(L^{-B}).
\]
后一项不能把 \(1_{Q(S_t(n))\ge ic}\) 当低模除数和。用点态上包
\[
          1_{Q(S_t(n))\ge ic}\le
            \frac1{i^4}
            \left(\sum_{p\in\mathcal P_t}\frac{\log_Xp}{c}1_{p\mid n}\right)^4 .
\]
合并重复素后这只增 \(4c\) 的支撑，逐模有界分解，不会超过**两宽度中更小的 \(12c\)**；该四次矩的独立期望有绝对上界。对每 i 用 LD57 (2) 评估两宽度之差，费用
\[
             \ll c^2 A\sum_{i\ge1}\frac{(i+12)^2}{i^4}\ll c^2 A .
\]
这是由多种身份宽度回到一份全表真素总价的步骤，不需每个 t 的真素单独总价。

最后 \(Q(S)>\xi\) 只需 LD54 §4 的两种粗输出上包与真实全身份尾，因式 (5) 及其阶乘版在 \(z=c2^{-\ell}\) 求和为 \(O_N(c^N)\) 对每个固定 N 均成立；不限层时无需 \(j_t-v\) 的限制。模型端同用指数矩。由此得 (1)。

## 5. 直接代回原口径

在 [Q §1](joint.md) 的真实首积权、平方斜坡与 \(\gamma_t,\pi_t\) 归一上，取 \(c=k^{-4}\)，先在每个 k 下令 X 无穷，再令 k 无穷。实际原始行总支撑 \(tX^{2a}=X^{1/2-u/2}\)，所以可直接用 BV 收 §1 第二项。由 LD54 §5 的主项及 [P §§4–5](first.md) 的原总截断余，对固定 \(.001\le\nu\le.165\) 有
\[
   \limsup_X {\bf E}_{\gamma_t\pi_t}
       \sum_\lambda |(f_\lambda)_t(S)-C_\lambda|
                 \ll_{i,v,\nu} k^{-8}+e^{-k/80}.                    \tag{5}
\]
这里从 .165 降到固定 \(\nu\) 时，P 的粗上包半径改成 \(\nu/2\)，紧化时短末素的双根筛深如有必要同缩，其常数可依 \(\nu\)；总截断仍按普通绝对尾收费。对 \(j=k+2-i\) 的中心计数层，层概率 \(\sim\varphi(v)/\sqrt k\)，故本式给**相对该层** \(O_{i,v,\nu}(k^{-15/2})\)。没有给任意稀层同样的相对二次价，不能将极稀层分母删掉；也没有把高门外的剩余低阶形状净量变成孪生素数下界。

复核见 [nested-tags97.py](nested-tags97.py)，仅查嵌套换基、阶梯代数及短矩。
