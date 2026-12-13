RIGOROUS_PARTIAL_RESULT

# C　任意步长的对数平方窗口及逐同余类结果独立复核

**PASS。** 按项目已证 Dirichlet GRH 的口径，接受[原稿](C-step-log-square.zh.md) (1) 的统一误差、充分大绝对常数 \(C\) 下每侧 \(\gg Z\) 个好点、以及每个允许同余类的推论。未发现需要撤回或削弱这些结论的缺口。第 6 节另从较弱的混合项界独立推出主要应用。没有确定哪一个给定的偶数有表示，也没有形式化、复编或作优先权判断。

本次为 cycle117 非作者复核。冻结稿 SHA-256 为 `E4214E705F3B665E2D7C1E3150797468BD012F6627738B8D8D75FFB7B62C03E9`。另核[平移稿](C-complete-kc-shifted.zh.md) `89843B247A84BC4A80E64F7C2F3C9441DC239C6269CB3B486D8648A6EE4978DA` 的素数前缀输入和[步长稿](C-complete-kc-step.zh.md) `A5BB6B571FCC61BB6F06351584D272041EDB3CFCBE81C97551856CC80C6A976C` 的二矩。以下从一维显式公式和格点计数分别推导。

## 1　复核的量词与局部常数

取充分大偶数 \(N,\ L=\log N,\ I=[N/4,3N/4]\)。令 \(d\ge1\) 为整数，\(Z\ge1\) 为实数，\(H=dZ\le N/8\)。故 \(d\le N/8\)。\(B(M)\) 为在 \(I\) 中满足 \(p+q=M\) 的有序真素数对的 \(\log p\log q\) 权和。记
\[
 \rho_r=\frac{1_{(r,d)=1}}{\varphi(d)},\qquad
 \mathcal U=\{r\bmod d:(r,d)=(N-r,d)=1\},\qquad
 S=d\,\#\mathcal U/\varphi(d)^2.
\]
在 \(p^\nu\Vert d\) 上排除 \(0,N\bmod p\)，若 \(p\mid N\) 只排一类。故
\[
 S=\prod_{p\mid d,\ p\mid N}\frac p{p-1}
   \prod_{p\mid d,\ p\nmid N}\frac{p(p-2)}{(p-1)^2},
 \qquad 0<c_0=\prod_{p>2}\!\left(1-(p-1)^{-2}\right)\le S
 \le d/\varphi(d)\ll L .
\]
最后用 \(d/\varphi(d)\le\zeta(2)\sum_{j\mid d}1/j\)。\(d=1\) 时唯一余数类给 \(S=1\)。若 \(d\) 为偶数则局部因子 2 已在 \(S\) 中，若 \(d\) 为奇数则奇 \(z\) 对应的 \(B(N\pm dz)=0\)，不再另乘或另除 2。

## 2　光滑显式公式的统一性

### 2.1　解析输入及局部零点计数

本机核对了以下原始声明。只取这些工具的数学内容，特别没有把某个固定光滑函数下的隐常数当成可变窗口下一致的常数。

| 源文件 | SHA-256 |
|---|---|
| 项目全特征无零与零点实部声明 | `BBB5F12022C13F0C2396FDE485DE666336658908B55F181CEB8ADC75FB99F091` |
| Mathlib 本原特征的函数方程，并见该文件第 206–223、262–269 行的伽马因子 | `56BD8A8B00C777CAA1D0E50804945BF31F6EF658ED9DC44C9FC28F9C23A39DCF` |
| Mathlib 的 \(\zeta(0)=-1/2\) | `DF672932018A87831A240E2FF669C675DA31C75F924D871FBA3D3F8A08FFB210` |
| 全特征前缀估计 | `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4` |

取模 \(d\) 特征 \(\chi\) 的本原诱导特征 \(\chi_*\)，导子 \(f\mid d\)。主特征恰对应 \(f=1\)，记指标为 \(\delta_\chi\)。设
\[
 D_0(s)=(s-1)^{\delta_\chi}L(s,\chi_*).
\]
先补证单位高度零点数和移线所需的对数导数界。令 \(A_0(t)=\sum_{n\le t}\chi_*(n)-\delta_\chi t\)，其为 \(f\) 周期且 \(O(f)\)。递推 \(b_j=f^{-1}\int_1^{1+f} A_j(t)dt,\ A_{j+1}(u)=\int_1^u(A_j(t)-b_j)dt\)。各 \(A_j\) 仍周期且 \(O_j(f^{j+1})\)。若
\[
 I_j(s)=(s+j)\int_1^\infty A_j(t)t^{-s-j-1}dt ,
\]
则先在 \(\Re s>1\) 有 \(L(s,\chi_*)=\delta_\chi s/(s-1)+I_0(s)\) 及 \(I_j=b_j+(s+j)I_{j+1}\)。展开至 \(I_3\) 把去极点函数延至 \(\Re s>-3\)，在 \(|s-(2+i\tau)|\le4\) 上给出 \(|D_0(s)|\ll f^4(2+|\tau|)^5\)。圆心处由欧拉乘积有 \(|D_0(2+i\tau)|\ge\zeta(4)/\zeta(2)\)。

记 \(Q_\tau=2f(2+|\tau|)\)。以无边界零的外半径 \((15/4,4)\) 用 Jensen 公式，半径 \(7/2\) 内零点数连重数为 \(O(\log Q_\tau)\)。再取无边界零的 \(R\in(3,7/2)\)，以 \(w=s-(2+i\tau)\) 为坐标，将内零 \(b\) 对应的 \(R(w-b)/(R^2-\bar b w)\) 逐个除去。无零商在边界模不变、中心模不减。用正调和函数“大常数倍 \(\log Q_\tau\) 减去商的对数模”，其中心值 \(O(\log Q_\tau)\)。半径 \(5/2\) 内 Poisson 核梯度一致有界，所以商的对数导数为 \(O(\log Q_\tau)\)。每个圆盘因子对数导数除 \(1/(w-b)\) 外的部分也一致有界。因而在此内盘避开零点处
\[
 \frac{D_0'}{D_0}(s)=
 \sum_{|\rho-(2+i\tau)|<R}\frac1{s-\rho}+O(\log Q_\tau).
\]

项目 GRH 给非平凡零点 \(\rho=1/2+i\gamma\)，其中 \(\#\{\gamma:j\le\gamma<j+1\}\ll\log(2f(2+|j|))\)。本原函数方程把左半平面的已完成函数转到右侧，无额外 Euler 因子。伽马因子的极点在偶特征的 \(0,-2,\ldots\) 或奇特征的 \(-1,-3,\ldots\)，皆简单。在 \(s=0\) 仅非主偶特征产生简单零，因为对偶非主特征在 1 非零。模 1 的 \(\zeta(0)\ne0\)。因此直线 \(\Re s=-1/2\) 至所有零点距离至少 \(1/2\)，上式给 \(|L'/L|\ll\log Q_\tau\)。在上下各单位高度带，可从总数 \(O(\log Q_\tau)\) 的邻近零点高度中避开半径 \(c/\log Q_\tau\) 的小区间，选到 \(-1/2\le\Re s\le2\) 上 \(|L'/L|\ll\log^2 Q_\tau\) 的水平边。这里上下两边可独立选，不要求复特征的零点在同一 \(L\) 函数内关于实轴对称。

### 2.2　随尺度变化的权

固定一个非负 \(\psi\in C_c^\infty((-1,1))\)，积分 1。可一开始固定同一个核，此后所有依赖核的常数均为绝对常数。取 \(1/100\le h\le N/500,\ a\in[h/N,6h/N]\)，令 \(W_a(v)=\psi((v-1)/a)\)，Mellin 变换为 \(M_a(s)\)。以下 \(D\) 是恒等算子或 \(a\partial_a\)。因 \(a\le6/500\)，在 \(v=e^t\) 坐标上 \(D W_a(e^t)e^{t\Re s}\) 支撑长 \(O(a)\)，第 \(j\) 次导数 \(O_j(a^{-j})\)。尺度导数的形状只是 \(-u\psi'(u)\)。故在 \(-1/2\le\Re s\le2\) 一致有
\[
 |D M_a(s)|\ll_j a(1+a|\Im s|)^{-j}.
\]

对 \((-L'/L)(s,\chi_*)x^sD M_a(s)\) 从 2 移至 \(-1/2\)，起始线绝对收敛。前述水平边消失，左直线总量至多
\[
 O\!\left(N^{-1/2}\!\int_{\mathbb R}a(1+a|t|)^{-3}
       \log(2f(2+|t|))dt\right)
 =O(N^{-1/2}\log(2f/a)).
\]
在 \(x\in[N/5,4N/5]\) 且 \(a\ge1/(100N)\) 时为 \(O(N^{-1/2}L)\)。水平边极限对每个参数先取，再由左侧积分和零点和的实估计获得统一界。主极点留数为 \(+\delta_\chi xD M_a(1)\)，其余零点带负号。零点 0 若有只费 \(O(a)\)，因本反演没有 \(1/s\) 因子。于是
\[
 F_a(x)=\sum_n\Lambda(n)\chi_*(n)W_a(n/x)-\delta_\chi x M_a(1),
 \qquad D F_a(x)=
 -\sum_\gamma D M_a(1/2+i\gamma)x^{1/2+i\gamma}
 +O(a+N^{-1/2}L).
\]
尺度导数可直接以新试验函数重做移线，无须对仅逐点控制的误差项求导。

## 3　从相对窗到可加平移的均方

设 \(x=Ne^y,\ b_\gamma=N^{i\gamma}D M_a(1/2+i\gamma)\)，\(B_j=\sum_{j\le\gamma<j+1}|b_\gamma|\)。此时 \(x\,dx=N^2 e^{2y}dy\)。用固定光滑紧支函数上包 \(e^{2y}\) 乘区间指标，平方展开后 Fourier 衰减给
\[
 \int_{N/5}^{4N/5}\!\left|\sum_\gamma D M_a(1/2+i\gamma)x^{1/2+i\gamma}\right|^2dx
 \ll N^2\sum_{j,k}\frac{B_j B_k}{(1+|j-k|)^2}
 \ll N^2\sum_j B_j^2 .
\]
单位带内不要求零点分离。由上节
\[
 B_j\ll a(1+a|j|)^{-3}\log(2f(2+|j|)),
 \qquad \sum_j B_j^2\ll a\big(1+\log^2(2f/a)\big)\ll aL^2 .
\]
后一式可把对数拆成 \(O(\log(2f/a)+\log(2+a|j|))\) 后作积分比较。余项平方积分 \(O(Na^2+L^2)\) 也可吸收。因此得到 \(O(N^2aL^2)=O(NhL^2)\)，其中 \(N^2\) 来自 \(x\,dx\)，而零点带求和给 \(a\)，没有遗漏尺度因子。

令 \(\lambda=\log(aN/h)\in[0,\log6]\)。对每个固定 \(x\)，用区间上平均值及导数积分给
\[
 \sup_\lambda |F_a(x)|^2\ll\int_0^{\log6}
   (|F_a(x)|^2+|a\partial_a F_a(x)|^2)\,d\lambda.
\]
先对 \(x\) 积分再用上述两界。现在可令 \(\lambda=\log(N/x)\in[\log(5/4),\log5]\)，即 \(a=h/x\)。此时 \(xM_a(1)=h\)，且 \(W_a(n/x)=\psi((n-x)/h)\)。这是对变中心使用均方界的必要步骤。直接把随 \(x\) 变的 \(a\) 放进固定 \(a\) 的积分估计并不充分。

高次素数幂数目至多 \(\sqrt N+O(N^{1/3}L)\)。其绝对误差的上确界 \(O(\sqrt N L)\)，积分 \(O(h\sqrt N L)\)，故平方积分 \(O(NhL^2)\)。实际支撑中的素数 \(p\ge N/5-h>N/8\ge d\)，诱导至本原特征的改动对这些素数为零，主特征指标也不变。故若 \(V_r(x)=\sum_{p\equiv r(d)}\log p\,\psi((p-x)/h)\)，则
\[
 \begin{aligned}
 \int_{N/5}^{4N/5}\sum_{r\bmod d}|V_r(x)-h\rho_r|^2dx
 &=\frac1{\varphi(d)}\sum_{\chi\bmod d}
 \int_{N/5}^{4N/5}
 \left|\sum_p\log p\,\chi(p)\psi((p-x)/h)-\delta_\chi h\right|^2dx\\
 &\ll NhL^2 .
 \end{aligned} \tag{A}
\]
非单位类全为零，乘法特征 Parseval 的 \(1/\varphi(d)\) 除掉了全部特征数。这里没有多项式或额外对数的模数损失。

## 4　格点夹逼、平移与边界

以下 \(0<\delta\le1/100,\ h=\delta H\ge1/100\)，自动 \(h\le N/800\)。令 \(J\subset[1,2]\) 非空，\(\sigma=\pm1,\ M(u)=N+\sigma Hu\)。将 \(I\) 的两端各外扩或内缩 \(h\) 得 \(I_\pm\)，把 \(J\) 的两端各外扩或内缩 \(2\delta\) 得 \(J_\pm\)，内缩不足时取空。令
\[
 K_\pm(u)=I_\pm\cap(M(u)-I_\pm),\qquad
 T_\pm=\frac H{h^2}\int_{J_\pm}\int_{K_\pm(u)}
  \sum_r V_r(x)V_{N-r}(M(u)-x)\,dx\,du .
\]
始终按固定余数 \(N-r\) 配对。即使 \(M(u)\) 不是整数，保留的同余仍严格是 \(p+q\equiv N\bmod d\)。对每个有序对，这个条件给唯一整数 \(z=\sigma(p+q-N)/d\)。换元 \(y=M(u)-x\) 后 \(dx\,dy=H\,dx\,du\)，两核在整个平面上的积分为 \(h^2\)。所以每对在乘 \(H/h^2\) 后的总核质量为 1。

支撑上有 \(|p-x|<h,\ |q-y|<h\)，故 \(|u-z/Z|<2\delta\)。若 \(p,q\in I\) 且 \(z/Z\in J\)，整个核均在上包中。若下包非零，则 \(p,q\in I\) 且 \(z/Z\) 严格位于 \(J\) 的两端之间。于是
\[
 T_-\ \le\ \sum_{z\in\mathbb Z,\ z/Z\in J} B(N+\sigma dz)\ \le\ T_+ .
\]
开、闭、半开、单点均被覆盖。空集直接为零。这里从未把一个离散格点近似为长度 \(1/Z\) 的实区间。所有中心均在 \([N/5,4N/5]\)，对给定 \(u\)，变换 \(x\mapsto M(u)-x\) 保长度，所以 (A) 可直接在 \(K_\pm(u)\) 及反射区间应用。

写 \(E_r=V_r-h\rho_r\)。两份常数项用 \(\sum_r\rho_r\rho_{N-r}=S/d\)。因 \(0<u\le2+2\delta\)，\(H\le N/8\)，两段相交实长度恰为 \(N/2-Hu\pm2h>0\)。得到
\[
 SZ\int_J (N/2-Hu)du+O(NSZ\delta).
\]
对固定 \(u\) 的双误差项按余数及 \(x\) 用 Cauchy，(A) 给上界 \(O(NhL^2)\)。再乘 \(H/h^2\)，并用 \(|J_\pm|\ll1\)，总成本 \(O(NL^2/\delta)\)。没有按 \(u\) 或按 \(d\) 另加一次总和。

## 5　两份混合项及统一误差

对任意区间 \(K\subset[N/5,4N/5]\)，直接换元有
\[
 \int_K\sum_r \rho_{N-r}V_r(x)\,dx
 =\frac h{\varphi(d)}\int\psi(t)
     \sum_{\substack{p\in K+ht\\ (N-p,d)=1}}\log p\,dt.
\]
作 \(\sum_{j\mid d,j\mid N-p}\mu(j)\) 容斥。支撑内 \(p>d\)，故 \((j,N)>1\) 时无解。其余 \(j\) 用单位类素数定理，所需形式是
\[
 \sum_{\substack{p\in K+ht\\ p\equiv N\bmod j}}\log p
 =\frac{|K|}{\varphi(j)}+O(\sqrt N L^5).
\]
这里 \(K+ht\subset[N/6,5N/6]\)。从带主项的全特征前缀估计 取两端之差、扣去高次素数幂、作乘法特征正交即可，所得甚至是 \(O(\sqrt N L^2)\)。前缀端点换成相应整数，保证区间内格点精确相同，主项长度至多差 2。该声明允许全部非零模数，故本处 \(j\le d\le N/8\) 无碍。

主项严格抵消。事实上
\[
 \sum_{\substack{j\mid d\\ (j,N)=1}}\frac{\mu(j)}{\varphi(j)}
 =\prod_{p\mid d,\ p\nmid N}\frac{p-2}{p-1}
 =\frac{\#\mathcal U}{\varphi(d)} .
\]
连同外面的 \(1/\varphi(d)\)，正是 \(S/d\)。故混合项内层积分满足
\[
 \left|\int_K\sum_r\rho_{N-r}E_r(x)\,dx\right|
 \ll h\,\tau(d)\sqrt N L^5/\varphi(d).
\]
另一项先反射中心再置换余数，完全同界。乘 \(H/h^2\) 及常数项中的 \(h\) 后，两项合计
\[
 O\!\left(Z\frac d{\varphi(d)}\tau(d)\sqrt N L^5\right)=O(ZN^{3/5}).
\]
取 \(\tau(d)\ll d^{1/20}\) 及 \(L^6\ll N^{1/20}\) 即足够，常数固定。尤其 \(Z\) 很大时不需要把这笔误差并入第一项。

汇总得到上、下包相对同一主项的绝对偏差均为
\[
 O\big(NSZ\delta+NL^2/\delta+ZN^{3/5}\big).
\]
取 \(\delta=\min(1,L/\sqrt{SZ})/100\)。第一种情形 \(H\ge1\)，第二种情形 \(HL/\sqrt{SZ}=d\sqrt Z L/\sqrt S\gg\sqrt L\)，故 \(h\ge1/100\) 最终成立。若 \(SZ\le L^2\)，前两项合计 \(O(NL^2)\)，否则为 \(O(NL\sqrt{SZ})\)。最终
\[
 \boxed{\displaystyle
 \sum_{z\in\mathbb Z,\ z/Z\in J}B(N+\sigma dz)
 =SZ\int_J(N/2-Hu)du
 +O\!\left(N(L\sqrt{SZ}+L^2)+ZN^{3/5}\right).}
\]
该估计一致于所有规定参数和端点。对长度 \(\ge\ell>0\) 的区间，主项至少 \(\ell SNZ/4\)，相对误差
\[
 O_\ell\big(L/\sqrt{SZ}+L^2/(SZ)+N^{-2/5}/S\big).
\]
因此 \(SZ/L^2\to\infty\) 时有相对渐近。若回到前稿 \(Z\ge8L^{16}\) 的范围，因 \(S\ll L\)，将绝对误差除以 \(NZ\) 得 \(O(L\sqrt{S/Z}+L^2/Z+N^{-2/5})=O(L^{-2})\)。

## 6　独立检查对数平方门槛与好点数

即便不使用第 5 节的容斥和前缀估计，仍能单独核对关键正比例推论。非单位 \(r\) 上 \(E_r\) 恒为零，所以单侧混合项的系数平方和为
\[
 \sum_{(r,d)=1}\rho_{N-r}^2=\#\mathcal U/\varphi(d)^2=S/d .
\]
直接对余数和中心用 Cauchy，内层积分至多 \(O(NL\sqrt{hS/d})\)。乘 \(H/h\) 并积 \(u\) 后为 \(O(NL\sqrt{SZ/\delta})\)。这给较弱的相对误差
\[
 O_\ell\left(\delta+\frac{L^2}{SZ\delta}+\frac{L}{\sqrt{SZ\delta}}\right).
\]
先固定足够小的 \(\delta>0\)，再取足够大的 \(C_\ell\)，便在 \(Z\ge C_\ell L^2\) 上得到至少半个主项。全窗 \(\ell=1\) 只需一个绝对常数。此交叉检查直接消费 (A)，与第 5 节的精确误差推导分开。

下面重新确认二矩没有隐含原步长稿的长窗限制。令 \(M=N+\sigma dz,\ D(M)=\prod_{p>2,p\mid M}(p-1)/(p-2)\)。[步长稿 §4](C-complete-kc-step.zh.md) 及[其独审第 5 节](C-complete-kc-shifted-independent.zh.md) 的 Selberg 上筛仅用两素数 \(>N^{1/20}\)，给 \(B(M)\ll ND(M)\)。逐奇素数 \(p\mid d\) 有 \(p\mid M\iff p\mid N\)。所以 \(D(M)\) 的该因子除以 \(S\) 的相应因子，总是 \((1-1/(p-1)^2)^{-1}\)。全部这些比值乘积至多 \(1/c_0\)。其余 \(p>Z\) 的总成本至多 \(\exp(O(L/Z))=O(1)\)。对 \(2<p\le Z,\ p\nmid d\) 的因子平方后，增量 \(b(p)=((p-1)/(p-2))^2-1\ll1/p\)，在这些素数支撑的平方自由积上乘法延拓。每个 \(j\) 只允许一个 \(z\bmod j\)，故
\[
 \sum_{Z\le z\le2Z}D(N+\sigma dz)^2
 \ll S^2\sum_j b(j)(Z/j+1)\ll S^2 Z .
\]
其中 \(\sum b(j)/j\) 绝对有界，\(\sum b(j)\) 至多固定对数幂。此证明只需 \(Z\gg L\)，不要求 \(dZ^2\ge NL^{16}\)。

取 \(Z\ge C_\ell L^2\)，一矩至少 \(\ell SNZ/8\)。去掉 \(B(M)<(\ell/32)SN\) 的点，总损失至多 \(\ell SNZ/16\)。由上述二矩和 Cauchy，至少 \(\gg_\ell Z\) 个点留下。每个点实际有序表示数至少 \((\ell/32)SN/L^2\)，因为每对对数权至多 \(L^2\)。它们自动是偶数。两个符号分别适用，不要求好点重合。准确格点范围为 \(Z\le z\le 2Z\)。若从第一步数起，可将常数放大一倍覆盖这一段，仍须满足总偏移距离限制。

## 7　每个允许同余类

取上节全窗常数 \(C\)，固定充分大的任意整数 \(q\)，\(Z=\lceil4C(\log q)^2\rceil\)。若 \(q\) 偶，必须 \(b\) 偶，满足时解偶数条件后的周期为 \(q\)。若 \(q\) 奇，任一 \(b\) 均可，周期为 \(2q\)。故在闭区间 \([10qZ,10qZ+2q]\) 内可为每个允许类找到偶数 \(N\equiv b\bmod q\)。这些 \(N\) 一致满足
\[
 \log N\le2\log q,\qquad Z\ge C(\log N)^2,\qquad H=qZ\le N/10.
\]
应用正号、\(d=q\)。\(M=N+qz\) 随整数 \(z\) 单射且始终在同一类，\(M\le12qZ+2q=O(q(\log q)^2)\)。至少 \(\gg(\log q)^2\) 个不同偶数的有序表示数 \(R_I(M)\) 各自满足
\[
 R_I(M)\gg S\,N/(\log N)^2
 \ge c_0\frac{10qZ}{4(\log q)^2}
 \gg q
\]
两素数都在 \([N/4,3N/4]\)，与 \(M\) 同阶。常数及“充分大”的门槛与 \(b\) 无关。该结论允许按类选 \(N\)，没有固定两个加数各自的余数，也没有指定哪一个 \(M\) 成功。

## 8　有限检查与剩余边界

用有理数核算 \(N=100,122,180,202\) 与 \(1\le d\le100\) 的 400 个单位类恒等式。另取 \(d=1,2,3,6,7,11\)，\(Z=1,2,7/2\) 并筛选 \(dZ\le N/8\)，两符号和四个端点选择 \([1,2],\{1\},[3/2,7/4],[99/50,2]\)，共 480 个窗口设置。仅为核对格点夹逼，取 \(h=H/100\) 及形状 \(1_{[-1/2,1/2]}\)。对 \(I\) 向外放宽 2 内的同余素数对，在 \((x,y)\) 平面按支撑矩形和 \(x+y\) 斜带求精确面积。矩形 \([a,b]\times[c,d']\) 内 \(x+y\le t\) 的面积为
\[
 \tfrac12\big((t-a-c)_+^2-(t-b-c)_+^2-(t-a-d')_+^2+(t-b-d')_+^2\big).
\]
共核对 82,936 个有序对实例。下包质量不超过开区间指标，闭区间指标不超过上包质量，且每个上包质量不超过 1。此处的矩形核只用于格点和归一化检查，未用于第 2、3 节的解析均方证明。

单点窗积分为零，所给误差上界不能保证其正性。允许的 \(d\) 始终为正，\(d=0\) 会同时破坏归一化及格点唯一性。因此本稿的有效结论是指定步长内有很多成功落点，不包含逐个指定大偶数的素数对下界。
