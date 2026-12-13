# 社区活跃 PR、B22 的一对特征与真实 A8

**快照与结论。** 对主仓 CGandGameEngineLearner/goldbach-proofs，按 GitHub pull metadata 和 changes 数据核对五个 PR；抓取时五条均 open、merged=false。下文的算术推导由本报告给出，不是 PR 已经提交了这些证明。特别是 B22 的一对原始特征不是 A8 总和的替代。主分支对照 b7915e0f7172b5a939700f953cc5a8b577d6841e。

## 1. 五项实际内容

|PR、head|核查|固定差 2 接口|
|---|---|---|
|[#9825](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/9825/files) a2d859a3bfbbbfa3dc03a1d88cec8278bcbf37b1|两文件，新增 Lean blob d1ba499af6e4e0d0d87fdb3b4c962583c1c4bb73。lean/Conjectures/Goldbach/MinorArcIntegralReduction.lean:52–62，Conjectures.Goldbach.MinorArcIntegralReduction，实调同文件 :23 far_gap_eq_minor、:38 norm_far_gap_le_minor_integral。可测 wide、任意在 [0,1] 可积的复 f，给全减 wide 等于余弧积分，及范数不超过余弧绝对值积分。|取 \(f(t)=|\sum_{X<p\le2X}e(pt)|^2e(2t)\)。全积分是真差 2 对，除最后两端点与同窗配对无异。wide 为空时三角界只有 \(\pi(2X)-\pi(X)\asymp X/\log X\)，不是 \(H\asymp X/\log^2 X\)。对特定宽弧仍须余弧单侧界。|
|[#9818](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/9818/files) 48116d3f0a10be0bb79f44f61b956c2f7dee954a|两文件，Lean blob 6c2012f657a8310ac11c045fc7a77352b6339050，lean/Conjectures/Goldbach/ModularInverseWindow.lean:159–177，Conjectures.Goldbach.ModularInverseWindow。:47,68,85,113 分别给逆元唯一、n>1 时单位性、均值最小平方偏差、Aset 与 Pset 等势。:27–39 的 u 在 [⌈n/3⌉,⌊2n/3⌋]，\(d\mid u(n-u)\)，逆元窗 [y,y+H) 且 y+H≤n。|在奇素模上 \(rs\equiv-2\) 即 \(r(-s/2)\equiv1\)，但后一变量需改窗。逆元映射本身仍为置换，均零子空间范数 1，未给超越本征范数的估计。|
|[#10463](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10463/files) e8a0bc1ae4a5e7b5be9e01889acb7c2da6a0cf98|只有 research/notes/balanced-semiprime-box-split.md，blob c9827f9a335a0e4288b4eabc952ee9235c8eebfd。:9–23 是有序、异素 \(q,r\in[\sqrt N/3,\sqrt N/2]\) 和 \(p+qr=N\)，:25–49 提议精确计数、主弧 \(\mathfrak S(N)/9\) 与指定偶数小弧误差三个接口。|无 Lean 文件，不是 \(rq-2\)；不能把 \(N-qr\) 当 \(qr-2\)。|
|[#10101](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10101/files) d55fd4df7d3f4d50eba1aa117d748eebc959bf7e|三份 JSON；原题 research/problems/goldbach/routes/frontier-type2-dyadic-matrix/tasks/L-goldbach-b22-signed-exceptional-packet-pair.json，blob 29f7c729cc6d482450dced22cd5ce66e548ad23a，statement 提议下述命题。|无 Lean 证明。下节另证，含 n=2。|
|[#10306](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10306) 00b82fd7d6d81348d088c84727bb5339b5b39ba3|所查 PR 当前 changes 为零，head 的 commit stats 亦空。主分支已有独立文件 [FqF3tFrobeniusDiffTwoPointChowla.lean:23–39](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/FqF3tFrobeniusDiffTwoPointChowla.lean#L23-L39)，同名 Conjectures.TwinPrimes 定理。:34 调 F3Chowla.chowla（Conclusion.lean:253–271），:38 调 F3Chowla.reduce。|声明是对每 ε>0、全部足够大 n，首一度 n 全体上 \(\left|\sum\lambda(F)\lambda(F^3-F)\right|\le\epsilon3^n\)。利用三特征恒等式 \(F^3-F=F(F-1)(F+1)\) 及位移换元；不等于固定整数 +2、有素权或线性深度粗筛。不能用 PR 自报作独立验收。|

## 2. B22 的原命题在纸面成立

令 \(f_1,f_2,n,S\) 为正整数，\(\chi_i\bmod f_i\) 为任意 Dirichlet 特征。设 \(D=\operatorname{lcm}(f_1,f_2)\)，两者乘积诱导自导数 \(f\mid D\) 的本原特征 \(\psi\)。令 \(s=kD,\ k\in J\subset\mathbb N,\ S\le s\le 2S\)，有限 J 与复数 b(k) 任意。原提议要求 \(C\ge0,G>0,\sqrt{f_1 f_2}\,G\le S\) 且
\[
 |b(k)|s^2\tau(s)\le C\sqrt{f_1f_2}\quad(k\in J).
\]
设 \(e(t)=\exp(2\pi it)\)。原始分子及其按共同导数剥离为
\[
 N_s(n)=\sum_{r\bmod s}^{*} \chi_1(r)\chi_2(r)e(-nr/s)
 =\tau(\psi;1)\sum_{t\mid(s/f,n)}
 \mu((s/f)/t)\psi((s/f)/t)\,t\,\overline{\psi}(-n/t).
\]
证明：对 \(u=s/f\) 用 \(1_{(r,u)=1}=\sum_{c\mid(r,u)}\mu(c)\)，先令 \(r=cy\) 后在模 \(s/c=ft\) 提升。内和按 t 的完整单位根求和，除非 \(t\mid n\) 否则为零；剩下为 t 份本原 Gauss 和。f=1 同样成立。此亦是本项目 [Fourier 第二轮](../../../route-fourier/round2.md) 原理逐项保留的精确式，不声称新的 Gauss 定理。

由 \(|\tau(\psi;1)|=\sqrt f\) 得 \(|N_s(n)|\le\sqrt f\,\tau(s)\gcd(n,s/f)\)。再用 \(\gcd(n,kD/f)\le(D/f)\gcd(n,k)\) 以及
\[
 \sum_{1\le k\le 2S/D}\gcd(n,k)
 =\sum_{\ell\mid n}\phi(\ell)\left\lfloor{2S\over D\ell}\right\rfloor
 \le (2S/D)\tau(n).
\]
对原 J 逐项三角即给
\[
 \left|\sum_{k\in J}b(k)N_{kD}(n)\right|
 \le {C\sqrt{f_1 f_2 f}\over S^2}\,{2S\over f}\tau(n)
 \le {2C\tau(n)\over G\sqrt f}.
\]
所用仅求完既约分子和后的三角，不是假定不同模数相位抵消。

固定 \(n=2\) 时得到 \(4C/(G\sqrt f)\)。还可直接写成
\[
 N_s(2)/\tau(\psi;1)=
 \mu(u)\psi(u)\bar\psi(-2)+
 2\,1_{2\mid u}\mu(u/2)\psi(u/2)\bar\psi(-1).
\]
所以若 u 的奇部含平方、或与 f 共享奇素、或 \(v_2(u)>2\)，该分子必为零。若只知 \(|b(k)|s^2\le C\sqrt{f_1 f_2}\)，逐项用至多 \(3\sqrt f\) 即得 \(6Cf/(D G\sqrt f)\)，仍是**固定特征对**的结果。

## 3. 准确对照 A8

用 [round2-discrete.md (A4)–(A8)](../../../route-fourier/round2-discrete.md)。此处的二次能量记 \(D_E=\sum_a\|x_a\|_2^2\asymp X\log X\)，不能与本报告的最小公倍数 D 混同。q 是素数，去主对角后 \(\chi\ne\xi\) 均非主，取 \(\chi_1=\chi,\ \chi_2=\bar\xi\) 就有
\[
 f_1=f_2=f=D=q,\quad S=q,\quad J=\{1\},\quad G\le1,\quad u=1.
\]
因此没有任何新删分母。对应本报告分子，实际系数为
\[
 b(1)={\zeta_\chi\bar\zeta_\xi\over q-1}
 \sum_{a\in\mathcal R}\bar x_{a+2}(\chi)x_a(\xi).
\]
原逐项 envelope 要求 \(C\ge 2q|\sum_a\bar x_{a+2}(\chi)x_a(\xi)|/(q-1)\)，不是已知绝对常数。即使另有该常数，仍须汇总每个 q 的全部特征对。

记 \(v_\chi^2=\sum_a|x_a(\chi)|^2\)。每一对的实际贡献绝对值至多 \(\sqrt q\,v_\chi v_\xi/(q-1)\le\sqrt q\,D_E/(q-1)=o(X)\)。任意 N 对之和绝对值由 Cauchy 至多 \(\sqrt{qN}\,D_E/(q-1)\)，故 \(N=o(q/\log^2 X)\) 的稀疏对可忽略。全部约 \(q^2\) 对不满足这一点；(A5) 的酉性只给 \(O(D_E)=O(X\log X)\)，(A8) 要的是单侧至 \((\mathfrak S-\epsilon)X\)。**没有证明 (A8)，没有改善真实全局余弧价格。**
