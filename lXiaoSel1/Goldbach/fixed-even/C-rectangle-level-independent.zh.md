# C　反射筛水平与高列总质量独立纸审

**裁定为通过。** 对五带中的所有合格列，在同一个充分大偶数 \(N\) 上，[水平稿](C-rectangle-level.zh.md) 的 (1)–(6) 和 §5 成立。固定 \(1/2<\theta<37/72\) 的良分解余项可用。端点只通过先取极限上界再令余量趋零得到常数
\[
 \limsup_{N\to\infty,\ 2\mid N}\frac{T_N}{S^2C_N}
 \le \frac{144}{37}(1+10^{-12})=3.89189189189578\ldots .
\]
没有证明水平 \(D=N^{37/72}\) 的余项。§5 排除了[换位稿](C-rectangle-switch.zh.md)及[勘误](C-rectangle-switch-erratum.zh.md)中以 \(400/101\) 为高列密度且具有指定高列总质量的那一个构造。没有排除任意单列取这个值，或所有修改后的对照。仍未得到 \(1.0001\) 的上界。

| 复核对象 | SHA-256 |
|---|---|
| [水平稿](C-rectangle-level.zh.md) | 1129B1FEC4DF4A0786CD7F7C61ED7B17B649CBBE4B714EB310F93EB4DC041950 |
| [同列二点稿](C-rectangle-pair-test.zh.md) | 5E4059B57984FEE23A11ABA18411FB510FB65CE225B8A408074DFD40B311A49D |
| [匹配稿](C-complete-pan-match.zh.md) | CD6170D8391B2826B6F76F895142739093BC55C28FD8AABC3DB165C18F7A30DB |
| [交叉稿](C-complete-pan-cross.zh.md) | E5223AC44080B9CA1998FFBF53D5D72AAAF1E8E8768F086086F62548B007238F |
| [三线性输入](C-complete-pan-bc.zh.md) | CC813AEFD669C2572113BA4EB8E93813C644C4B856FEB6CF4A261B63D72F10D4 |
| [换位稿](C-rectangle-switch.zh.md) | 618796B8C479F484B8CB0FB5768BAB3EEF078B3E214F62E9BCE3A9B49DD4D283 |
| [换位勘误](C-rectangle-switch-erratum.zh.md) | 56E7B9AE222610DD8063CDB7C132D7B9379D0322DEE3F3DD0A17322A4ADAE40E |

沿用[二点独审](C-rectangle-pair-test-independent.zh.md)对线性筛 A.1 及带权首矩的核对。以下另算改参影响的各项。Bettin–Chandee 三线性界取上表输入 (3)，照本机固定版声明第 64–81 行复核其参数和两项，SHA-256 为 2B2075A530B4A95457D1E59D1E25B1E4D53AE86C7971AE1DA530A980B7753B27。未重新证明或编译该定理。

## 一　分解与平方

令 \(L=\log N,\ MV\asymp N,\ N^{.0009}\le V\le N^{.494}\)。取
\[
 \delta=\min(.0002,(37/72-\theta)/10),\quad
 Q=VN^{-\delta},\quad R_*=N^\theta/Q.
\]
本范围有 \(1<Q<N^\theta\)。分解一次后对 \(q\le Q,\ r\le R_*\) 切独立二倍区间，以 \(P,R\) 为各自左尺度。若 \(4PR>D_0=\sqrt N/L^{B_0}\)，保留整盒，则
\[
 P\le Q,\qquad P>D_0/(4R_*),\qquad PR\le N^\theta,\qquad
 N^\delta\le V/P<4N^{\theta-1/2+\delta} L^{B_0},\qquad
 VR\le N^{\theta+\delta}.
\]
末式用 \(R\le R_*\)，故无需同时在 \(PR\) 和 \(V/P\) 上取最坏值。若再加 \(qr>D_0\) 的逐对限制，下文去掉 \(q\) 权的步骤就需要重做。

记 \(\mathcal B=MV^2/P\)。对 \(q,m\) 作 Cauchy，外因子平方 \(O(PM)\)，可去掉任意模不超过 1 的 \(\alpha_m,\gamma_q\)。取原稿的非负光滑窗 \(W\)，扩张后 \(mn\le1.05\cdot3N/4<N\)。须证
\[
 \sum_{(q,N)=1}\sum_m W(m/M)
 \left|\sum_{r,n}\lambda_r 1_{\mathbb P}(n)1_{(r,N)=(n,qr)=1}
 \left(1_{mn\equiv N\bmod qr}-\frac{1_{(m,qr)=1}}{\varphi(qr)}\right)\right|^2
 \ll_{\theta,E}\mathcal B L^{-2E}.
\]
区间限制均保留。写 \(r_1=gu,r_2=gv,(u,v)=1,c=qg,k=cu,k'=cv,t=cuv\)。
于是 \(c=(k,k'),\,t=[k,k']\)，允许 \(q\) 与 \(r_i\) 不互素。两个进程的相容条件为 \(n_1\equiv n_2\bmod c\)，因为 \(N,n_1,n_2\) 在模 \(c\) 都可逆。相容时占模 \(t\) 的一类。固定模 \(k\) 的单位类后，模 \(k'\) 仍为单位的比例为 \(\varphi(k')c/(k'\varphi(c))\)。故两个交叉项各有主系数 \(1/(t\varphi(c))\)。均值积用 \(\varphi(k)\varphi(k')=\varphi(t)\varphi(c)\) 得同一系数。含符号的合并零频为
\[
 \frac{M\widehat W(0)}t
 \left(1_{n_1\equiv n_2\bmod c}-\frac1{\varphi(c)}\right).
\]

## 二　大公因子、对角与素数短列的零频

以下费用均以 \(\mathcal B\) 归一。令 \(G=N^{\delta/20}\)。

* 固定 \(g\) 至多 \(O((R/g)^2)\) 个模数对，\(O(P)\) 个 \(q\)，相容素数对至多 \(O(V^2/(Pg)+V)\)。乘 \(O(Mg/(PR^2))\)，得 \(O(N^{o(1)}(g^{-2}+P/(Vg)))\)，也覆盖减掉的 \(1/\varphi(c)\) 项。\(g>G\) 总费用为 \(O(N^{o(1)}(1/G+P/V))\)。
* 单独从两进程项及其零频删去 \(n_1=n_2\)。真计数由非零差 \(N-mn_1\) 的三个约数控制，零频用 \(O(V)\) 对，合计 \(O(N^{o(1)}P/V)\)。合并零频中小 \(g\) 的对角仍留在均方里。对 \(g>G,\ n_1\ne n_2\) 的真计数，固定 \(m,n_1\) 后 \(qg\mid N-mn_1\) 的选择数至多 \(N^{o(1)}\)，非零差 \(n_1-n_2\) 必为 \(qg\) 倍数，故只有 \(O(V/(Pg))\) 个选择。余下两模数又由两非零差控制。费用 \(O(N^{o(1)}/G)\)。

小 \(g\) 的合并零频可另作较短证明。置 \(C=Pg\)，则 \(c\asymp C\ll V N^{-19\delta/20}\)。对充分大 \(N\)，每个短列素数 \(n\asymp V\) 都大于这个范围内的 \(c\)。对固定 \(r\) 置 \(z_n=1_{\mathbb P}(n)1_{(n,r)=1}\)，限在原区间。记 \(E_r(c,a)\) 为其在模 \(c\) 单位类 \(a\) 的和减去各单位类的平均。字符正交并按原始导子 \(d\) 合并给
\[
 \sum_{c\asymp C}\sum_a^*|E_r(c,a)|^2
 \ll L\sum_{1<d\ll C}\frac1d
       \sum_{\chi\bmod d}^{\rm prim}\left|\sum_n z_n\chi(n)\right|^2 .
\]
确实，诱导字符与原始字符在这些 \(n\) 上逐点相等，且
\(\sum_{c\asymp C,\ d\mid c}1/\varphi(c)\ll L/d\)。因此可省去切大 \(\tau(c)\) 和展开 \(s\mid n\) 的步骤。

令 \(T=L^B\)。对 \(1<d\le T\)，去掉 \(n\mid r\) 至多影响 \(O(L)\) 枚素数，Siegel–Walfisz 给任意 \(O_{A',B}(V L^{-A'})\)，因 \(\log V\gg L\)。对 \(d>T\) 用乘法大筛，各二倍段 \(d\asymp D'\) 在括号内付 \(\ll (D'+V/D')V\)。故均方
\[
 \ll L^{O(1)}(CV+V^2/T+T V^2 L^{-2A'}).
\]
合并零频对 \(n_1,n_2\) 的和正是两个偏差向量的内积。对 \(q\) 用 Cauchy，放宽 \(qg\) 至全段后用上式。固定 \(g\) 的相对乘数为 \(O(1/(gV^2))\)，故 \(g\le G\) 合计
\[
 \ll L^{O(1)}(PG/V+1/T+T L^{-2A'}).
\]
先定 \(B\)，再定 \(A'\)，可付开平方前所需的任意对数幂。这里未将 \(N^{o(1)}\) 与对数节省相乘。

## 三　交叉误差须单独重算

均值积的取整误差至多 \(N^{o(1)}P R^2V^2/(PR)^2\)，相对费用 \(N^{o(1)}/M\)。交叉项的旧取整界 \(PR/M\) 在本范围可能增大。对第一进程乘第二均值，进程已给 \((m,k)=1\)，第二均值只需展开 \((m,r_2)=1\)。固定 \(\ell\mid r_2,\ (\ell,k)=1\)，记 \(B(k')=\sum_{(n,k')=1}1_{\mathbb P}(n)\)。合并 \(k=qr_1\) 的系数为
\[
 b_{k,\ell}=1_{(k,\ell)=1}\mu(\ell)
 \sum_{\substack{qr_1=k,\ \ell\mid r_2\\(kr_2,N)=1}}
 \lambda_{r_1}\overline{\lambda_{r_2}}\frac{B(qr_2)}{\varphi(qr_2)} .
\]
至多 \(\tau(k)\) 个 \(q\)，每个有 \(O(R/\ell)\) 个 \(r_2\)，故
\(|b_{k,\ell}|\ll N^{o(1)}V/(P\ell)\)。此系数独立于第一短列的 \(n\)。对 \(\ell\mid m\) 与 \(mn\equiv N\bmod k\) 的交集，主项为 \(M\widehat W(0)/(k\ell)\)。恢复 \(\ell\) 的反演即第一节所用交叉主项。

当 \(\ell>N^{.001}\)，真项按 \(m\) 的倍数和 \(k\mid N-mn\ne0\) 计，主项按 \(\sum_{k\asymp PR}1/k\ll1\) 计。二者每个 \(\ell\) 均至多为 \(N^{o(1)}V/(P\ell)\) 乘 \(MV/\ell\)。归一再求和得 \(N^{-.001+o(1)}\)。

对 \(\ell\le N^{.001}\)，写 \(U=PR,\ Y=\ell V,\ M'=M/\ell,\ z'=\ell n\)，\(M'Y\asymp N\)。对 \(m'=m/\ell\) 作 Poisson，非零频为
\[
 \frac{M'}k\sum_{f\ne0}\widehat W(fM'/k)e(fN\overline{z'}/k),
 \qquad (z',k)=1 .
\]
提出 \(V/(P\ell)\) 后，\(k,z'\) 两列的系数分别为 \(O(N^{o(1)})\)。固定 \(\ell\) 的限制 \(\ell\mid z'\) 在 \(z'\) 轴单独实施。设 \(F_\times=U/M'\asymp UY/N,\ s=F/F_\times\)。在 \(|f|\asymp F\) 处，正负分开，三线性整参数为 \(\pm N\)。乘范数及 \(M'/k\) 后两项为
\[
 \ll N^{o(1)}(1+s)^{-6} F_\times^{-1}
 \left((FUY)^{17/20}(U+Y)^{1/4}
 +(FUY)^{7/8}(F(U+Y))^{1/8}\right).
\]
窗的多取若干阶衰减已吸收 \((1+NF/(UY))^{1/2}\) 与频率小幂。以 \(F=F_\times\) 处为基准，两项另带 \(s^{17/20},s\)，故两端二进可和，即使 \(F_\times<1\)。令 \(d=\log U/L,\ y=\log Y/L\)，则
\[
 \begin{aligned}
 3/20+7(d+y)/10+\max(d,y)/4&\le1231/1250=.9848,\\
 7(d+y)/8+\max(d,y)/8&\le7577/8000=.947125
 \end{aligned}
\]
使用 \(d<.514,\ y\le.495\)。乘回 \(V/(P\ell)\)，除以 \(\mathcal B\asymp NV/P\)，对 \(\ell\) 的调和和仅损对数。小 \(\ell\) 相对费为 \(O(N^{-.0152+o(1)})\)，共轭交叉项相同。原稿的 \(-.015\) 留有余量。

## 四　两个真进程的非零频

只在 \(g\le G,\ n_1\ne n_2\) 工作。此时 \(h=(n_1,n_2)=1\) 由二者为不同素数保证。令
\[
 n_1-n_2=cj,\qquad mn_1=N+cuA,\qquad mn_2=N+cvB'.
\]
直接相减得 \(n_2u A-n_1v B'=Nj\)。
\((n_2u,n_1v)=1\) 恰好表达 \((u,v)=(n_1,u)=(n_2,v)=(n_1,n_2)=1\)，并未额外要求 \((n_2,u)=(n_1,v)=1\)。因此
\[
 \frac{m}{t}\equiv\frac{Nj\,\overline{n_2u}}{n_1v}+\frac{N}{t n_1}\pmod 1 .
\]
反过来，给定差式和上述互素条件，就有 \((qg,n_1n_2)=1\)，因为任一公素因子必同时整除 \(n_1,n_2\)。原有 \((qguv,N)=1\) 可分在各轴上。没有模 \(h\) 的额外相位或求和。

设 \(F_0=PR^2/(gM),\ J_0=V/(Pg),\ Z=VR/g\)。Poisson 后在 \(|f|\asymp F\) 的光滑因子
\[
 \frac M{t}\widehat W(fM/t)e(fN/(t n_1))
\]
及相应归一化变量的各一次混合导数均为 \(O_J(F_0^{-1}(1+F/F_0)^{-J})\)。因为 \(N/n_1\asymp M\)，光滑相位大小为 \(O(F/F_0)\)。多变量分部后可对独立子区间估计。

对每个 \(0<|j|\ll J_0\) 插入 \(\int_0^1 e(\xi(n_1-n_2-qgj))d\xi\)。在积分中可删去 \((qg,n_1n_2)=1\)，因差式会恢复它。Cauchy 已去掉原 \(q\) 权，其余只剩 \((q,N)=1\) 和截短区间，故
\[
 \int_0^1\left|\sum_{q,\ (q,N)=1}e(-\xi qgj)\right|d\xi
 \ll \tau(N)\log(2P).
\]
对 \((q,N)=1\) 反演后每个等差段的步长乘 \(gj\) 仍为非零整数，绝对积分就是普通 Dirichlet 核的绝对积分。这里不付 \(P\)。

在固定 \(\xi\) 下，将 \(n_2,u\) 合成一轴，将 \(n_1,v\) 合成另一轴，合并重数至多为除数函数。两组长度皆 \(\asymp Z\)，各系数可独立附着，唯一跨轴限制为两乘积互素。三线性整参数为 \(\pm Nj\)，三范数之积至多 \(N^{o(1)}(FZ^2)^{1/2}\)。
由 \(F_0J_0\asymp Z^2/N\)，有 \(N|j|F/Z^2\ll F/F_0\)。如上一节吸收衰减后，每个 \(j\) 的频段费用至多
\[
 \frac{N^{o(1)}}{F_0}(1+F/F_0)^{-6}
 \left((FZ^2)^{17/20}Z^{1/4}+(FZ^2)^{7/8}(FZ)^{1/8}\right).
\]
二进求和可代 \(F=F_0\)。再乘 \(J_0\) 并用 \(F_0\mathcal B=gZ^2\)，归一得
\[
 \frac{N^{o(1)}}g\left(J_0^{3/20}N^{-17/20}Z^{33/20}
 +N^{-1}Z^{15/8}\right).
\]
固定 \(\theta\) 时，两项的 \(N\) 指数上限，略去可任取的小幂及对数损失，分别为
\[
 \begin{aligned}
 \tfrac3{20}(\theta-\tfrac12+\delta)-\tfrac{17}{20}
   +\tfrac{33}{20}(\theta+\delta)
 &=\tfrac95(\theta+\delta-37/72)<0,\\
 -1+\tfrac{15}{8}(\theta+\delta)&<-7/192 .
 \end{aligned}
\]
\(g\) 仅付调和和。先固定 \(\theta,\delta\)，再将三线性估计中的小幂取到足够小。第一项在形式端点 \((\theta,\delta)=(37/72,0)\) 只给零指数。合并上述估计，再开平方，得到原稿 (5)。

**有限算例。** 另取 \(N=202\)，遍历 \(1\le q,r_1,r_2\le7\) 及 \(n_i\in\{3,5,7,11,13,17,19,23\}\)，保留 \((kk',N)=(n_1,k)=(n_2,k')=1\)。整数枚举 \(m\bmod t\) 验证
\[
 \sum_{m\bmod t}
 \left(1_{mn_1\equiv N\bmod k}-1_{(m,k)=1}/\varphi(k)\right)
 \left(1_{mn_2\equiv N\bmod k'}-1_{(m,k')=1}/\varphi(k')\right)
 =1_{n_1\equiv n_2\bmod c}-1/\varphi(c)
\]
共 2869 组。在相容且 \(n_1\ne n_2\) 的 970 组上，用有理数验证相位两边相差整数，含 322 组满足 \((q,r_1r_2)>1\)、\((n_1,v)>1\)、\((n_2,u)>1\) 至少一项。此检查只检验恒等式。

## 五　消费、量词和旧模型

* 同列二点稿 (C) 中低盒 \(4PR\le D_0\) 的 \(\tau(d)\) 加权绝对余项仍由原大筛控制。其余整盒适用 (5)。恢复 \(qr\mid\Pi(z)\) 时先分别限制两轴，再对公因子反演，\(l\le L^{J'}\) 的整除条件分入各自系数，较大 \(l\) 在真项强制 \(l^2\mid N-ab\)。真项与均值费用仍分别为 \(NL^{-J'/2+O(1)}\) 和 \(NL^{-J'+O(1)}\)。由精确单位类均值换至 \(1/\varphi(d)\) 时，所有 \(p\mid ab\) 均大于 \(N^{.0002}\)，调和尾的节省不变。删去 \(a\mid N\) 仍费 \(N^{1-.0009+o(1)}\)。这些环节不需 \(D\le N^{.505}\)，但大模数结论只对分解后的有号和成立。
* \(N\) 偶数使局部筛密度 \(1_{p\nmid N}/(p-1)\) 在 2 处为零。取 \(z=\sqrt D\)，\(F(2)=e^\gamma\) 与筛积 \(S e^{-\gamma}(1+o(1))/\log z\) 配合，乘 \(L\) 覆盖真素数权，得到 \(2/\theta\)。对任意固定 \(\eta>0\)，先选固定 \(\theta<37/72\) 使 \(2/\theta<144/37+\eta/4\)，再定线性筛精度。对每列选择使正超额达到最大值的区间，逐个公共素数格选择完全包含它的列，作为该盒上固定的 \(m\) 轴系数。每列只漏至多两个端格。总费 \(O(N^{.999}L+NL^{2-K})\)，足以通过细化网格并提高误差精度得到原稿 (2)。
* 写 \(\epsilon=10^{-12}\)。固定第一端后，第二端最多两个区间，对它使用 (2) 的 \(\eta/2\) 版。记该版列误差为 \(E_b\)。因 \(M_b/K_b\le L\)，合计归一误差至多 \(2L\sum E_b/(S^2 C_N)\ll_{\eta,A'}L^{2-A'}\)。第一端保留真素数，二点稿 (E)、(F) 仍给 \(J=(1-\lambda)^2-(1-\mu)^2\) 乘 \(1+\epsilon\) 和 \(1+O(1/L)\)，另有任意对数幂绝对误差。普通最大型 BV 在此只用到 \(ad\le N^{.4984+o(1)}\)。两端点全列共用，可随 \(N\) 变化。用 \(\eta/2\) 的剩余空间吸收相对误差，得 (3)，包括 \(J=0\) 情形。取全带、固定 \(\eta\) 求上极限，最后令 \(\eta\downarrow0\)。不能由此删去固定精度 \(1+\epsilon\)，也不须让 \(\theta\) 随 \(N\) 改变。
* 令 \(\mathcal H=\{b:w_b=1,\ M_b\ge3.92 S K_b\}\)。(2) 取 \(J=I_b,\eta=.01\) 时，在 \(\mathcal H\) 上有
\[
 M_b-(144/37+.01)SK_b
 \ge \left(1-\frac{144/37+.01}{3.92}\right)M_b
 =\frac{67}{14504}M_b.
\]
故 \(\sum_{\mathcal H}M_b\ll_A NL^{-A}\)。由[矩形修订稿 §5](C-rectangle-corrected.zh.md) 的权 \(V(b)\) 一致有界且支撑在 \(w=1\)，除以 \(SH\) 后这些列的质量为 \(o(1)\)。同列二点至多为 \(\sum_{\mathcal H}u_bM_b^2/K_b\le L\sum_{\mathcal H}M_b\)，除以 \(S^2 C_N\) 后也趋零。
* 在旧对照的五带大素数列上，(8) 给 \(r_b^\flat=(400/101)Z_b+o(1)\) 一致成立。因 \(400/101-3.92=102/2525>0\)，所有 \(Z_b=1\) 的列对充分大 \(N\) 都在相应高列集中。按[换位稿 §5](C-rectangle-switch.zh.md) 的实现，这些列在 \(SH\) 单位的 \(V\) 质量趋于
\[
 1.956+4\lambda_{\rm sw}(.44-.04\log12)>3.19,
 \qquad \lambda_{\rm sw}=1/(2v),\quad .539<v<.545.
\]
即使以 \(v=.545\) 代入，下界也超过 3.2059。若它满足 (2)，上述质量应趋零，矛盾。这里用的是整批高列的质量，未由单列 \(r_b^\flat>3.92\) 或全带二点大于 \(1.008\) 推出矛盾。

**边界。** 此排除不覆盖所有振幅。仅就大素数列平均，若取 \(c'=144/37\)，把成功概率换成 \((1+\lambda_{\rm sw}R(u_b))/c'\)，仍在 \([0,1]\) 内，因为 \(R\le\log12\)，\(1+\log(12)/(2\cdot.539)<3.31<c'\)。平均不变，原先的 \(3.92\) 判别却不再命中。此处仅核该平均与阈值，无意断言改动模型满足所有真实算术输入。纸审未改变真实母题的开放状态。
