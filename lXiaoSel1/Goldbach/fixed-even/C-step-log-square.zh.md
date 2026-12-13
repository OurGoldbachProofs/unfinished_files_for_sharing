# C　任意正步长上相邻一批双素数表示的统一估计

**结论。** 固定一个充分大的偶数 \(N\)，可以选任意正步长 \(d\)。若沿一个方向查 \(C(\log N)^2\) 个相邻步、总距离仍在规定的中段内，至少有固定正比例的落点有很多双素数表示。常数 \(C\) 要足够大，本稿没有算出它。步长无需取平均，也不需要 \(N\) 在某个密度一集合中。没有指定其中哪一个落点成功。

本稿使用项目采用的 Dirichlet GRH 定理及经典 Dirichlet \(L\) 函数工具，是纸面推导。将[步长稿](C-complete-kc-step.zh.md)的整体加法频率绝对估计换成短区间的平均平方估计。普通连续短区间的对数平方量级有长期先例。本文不主张优先权，未做 Lean 形式化。

## 1　命题与可用范围

置 \(L=\log N,\ I=[N/4,3N/4]\)，按有序对记
\[
 B(M)=\sum_{\substack{p,q\in I\ \mathrm{prime}\\p+q=M}}\log p\log q,\quad
 S=\frac d{\varphi(d)^2}\#\{r\bmod d:(r,d)=(N-r,d)=1\}.
\]
当 \(d=1\) 时只有一个类，\(S=1\)。以下取任意整数 \(d\ge1\)、实数 \(Z\ge1\)、\(H=dZ\le N/8\)，任一符号 \(\sigma=\pm1\)，以及任意开闭区间 \(J\subset[1,2]\)，允许单点及空集。则一致有
\[
 \boxed{\displaystyle
 \sum_{z\in\mathbb Z,\ z/Z\in J} B(N+\sigma dz)
 =S Z\int_J(N/2-Hu)\,du+
 O\!\left(N\big(L\sqrt{SZ}+L^2\big)+Z N^{3/5}\right).}                     \tag{1}
\]
常数绝对。若 \(SZ/L^2\to\infty\)，每个长度有统一正下界的窗口内有相对渐近。若 \(Z\ge C L^2\) 且 \(C\) 是足够大的绝对常数，在 \(Z\le z\le2Z\) 中有 \(\gg Z\) 个落点各有 \(\gg S N/L^2\) 个有序表示。对任一固定正长度子区间也成立，常数可依赖长度。两个符号分开计。

当 \(d\) 奇时奇数 \(z\) 不可能成功，主项已经为此调整。当 \(d\) 偶时每一项都是偶数。按中国剩余定理，\(S\) 等于[步长稿式 (2)](C-complete-kc-step.zh.md) 的乘积，满足 \(c_0\le S\le d/\varphi(d)\ll L\)，其中 \(c_0=\prod_{p>2}(1-(p-1)^{-2})>0\)。因此这确实改善了以 \(dZ^2\ge NL^{16}\) 为前提的长窗口要求。原稿的精度也保留，在原范围 \(Z\ge8L^{16}\)，(1) 的绝对误差为 \(O(NZ/L^2)\)。

## 2　均方工具，中心可作加法平移

固定非负函数 \(\psi\in C_c^\infty((-1,1))\)，积分为 1。取 \(1/100\le h\le N/500\)。令
\[
 V_r(x)=\sum_{\substack{p\ {\rm prime}\\p\equiv r\ (d)}}\log p\,
         \psi((p-x)/h),\qquad \rho_r=\mathbf1_{(r,d)=1}/\varphi(d).
\]
对 \(d\le N/8\) 有
\[
 \int_{N/5}^{4N/5}\sum_{r\bmod d}|V_r(x)-h\rho_r|^2\,dx
       \ll N h L^2.                                             \tag{2}
\]
特别是右端没有额外的 \(d\)。支撑上的素数均大于 \(d\)，非单位类严格为零。按乘法特征 Parseval，只须对模 \(d\) 每个特征估计
\[
 \int_{N/5}^{4N/5}
  \left|\sum_p(\log p)\chi(p)\psi((p-x)/h)-\delta_\chi h\right|^2dx
   \ll N h L^2,                                                  \tag{3}
\]
其中 \(\delta_\chi\) 为主特征指标。用诱导的本原特征 \(\chi_*\) 替换，不改变素数和及指标。以下导子 \(f\le d\)，包含 \(f=1\)。

### 2.1　相对尺度上的均方

先设 \(a\) 在 \([h/N,6h/N]\)，令 \(W_a(v)=\psi((v-1)/a)\)，\(M_a(s)=\int_0^\infty W_a(v)v^{s-1}dv\)。下文对 \(D=1\)（恒等算子）和 \(D=a\partial_a\) 一致。在 \(-1/2\le\Re s\le2\) 内，按 \(\log v\) 分部积分有
\[
 |D M_a(s)|\ll_j a(1+a|\Im s|)^{-j} .
\]
这里 \(a\partial_a W_a\) 的形状为 \(-u\psi'(u)\)，支撑及常数仍统一。对
\[
 F_a(x)=\sum_{n\ge1}\Lambda(n)\chi_*(n) W_a(n/x)
                        -\delta_\chi xM_a(1)
\]
用经典显式公式，按重数计零点，得
\[
 D F_a(x)=-\sum_{\gamma} D M_a(1/2+i\gamma)x^{1/2+i\gamma}
                +O(a+N^{-1/2}L).                                \tag{4}
\]
为明确归一，在 \(\Re s=2\) 反演 \((-L'/L)(s,\chi_*)x^s D M_a(s)\)，移至 \(-1/2\)。极点 1 给被减掉的一项，非平凡零点用 Dirichlet GRH，零点 0 若有则贡献 \(O(a)\)。左边由函数方程、Stirling 和 \(3/2\) 上绝对收敛得 \(L'/L\ll\log(2f(2+|t|))\)，积分为 \(O(N^{-1/2}\log(2f/a))\)。经典单位区间零点计数为 \(O(\log(2f(2+|t|)))\)，在上、下各单位高度带可择远离零点的水平线，按部分分式展开对数导数至多对数量级的平方，故水平项消失。公式随 \(a\) 微分也可直接使用变换后的试验函数。

把 \(x=Ne^y\) 代入，以固定非负光滑函数上包 \(y\) 的积分区间。记 \(b_\gamma=N^{i\gamma}D M_a(1/2+i\gamma)\)。窗口的 Fourier 变换快速下降，于是
\[
 \int_{N/5}^{4N/5}\left|\sum_\gamma b_\gamma x^{1/2}e^{i\gamma y}\right|^2dx
 \ll N^2\sum_{j\in\mathbb Z}
      \left(\sum_{j\le\gamma<j+1}|b_\gamma|\right)^2
 \ll N^2 a L^2.
\]
第一步按两个整数频段之差用可和核 \((1+|j-k|)^{-2}\)，第二步用单位区间计数和 \(a\gg1/N\)。误差项也被吸收。故 \(\int|D F_a|^2dx\ll N h L^2\)。

### 2.2　从相对窗回到固定长度

令 \(\lambda=\log(aN/h)\in[0,\log6]\)，用这个固定区间上的一维 Sobolev 估计
\[
 \sup_\lambda |F_a(x)|^2\ll\int_0^{\log6}
        (|F_a(x)|^2+|a\partial_a F_a(x)|^2)\,d\lambda .
\]
对 \(x\) 积分即可在同一上界下取 \(a=h/x\)。这时 \(xM_a(1)=h\)，窗口恰为 \(\psi((n-x)/h)\)。从 \(\Lambda\) 删去真素数幂 \(p^j,\ j\ge2\)，其绝对误差函数由非负和上界。其上确界为 \(O(\sqrt N L)\)，在 \(x\) 上的积分为 \(O(h\sqrt N L)\)，因为总共有 \(O(\sqrt N)\) 个这样的幂，每个对数权不超过 \(O(L)\)。相乘即得所需均方。故 (3)、(2) 成立。

## 3　配对两个短窗，保留同余和所有边界

设 \(0<\delta\le1/100,\ h=\delta H\ge1/100\)。把 \(I\) 两端各外扩 \(h\) 或内缩 \(h\)，得 \(I_+, I_-\)。把 \(J\) 两端各外扩或内缩 \(2\delta\) 得 \(J_+,J_-\)，内缩过头时取空。记 \(M(u)=N+\sigma H u\)，\(K_\pm(u)=I_\pm\cap(M(u)-I_\pm)\)，以及
\[
 T_\pm=\frac{H}{h^2}
 \int_{J_\pm}\int_{K_\pm(u)}
       \sum_{r\bmod d} V_r(x)V_{N-r}(M(u)-x)\,dx\,du.
\]
上、下分别夹住 (1) 的左端。确实，乘积只要求 \(p+q\equiv N\pmod d\)，该同余不随实变量 \(u\) 改变。每对贡献的中心满足
\[
 |p-x|<h,\quad |q-(M(u)-x)|<h,\quad
  |u-\sigma(p+q-N)/H|<2\delta .
\]
无约束积分乘 \(H/h^2\) 后恰为 1，来自 \((x,u)\mapsto(x,M(u)-x)\) 的 Jacobian \(H\)。上包包含每个应计对的全部质量，下包每个有贡献的对都符合条件，且单对至多 1。开闭端点和单点均适用。空集可直接处理。

将 \(V_r=h\rho_r+E_r\) 代入。主项由 \(\sum\rho_r\rho_{N-r}=S/d\) 与 \(|K_\pm(u)|=N/2-Hu\pm2h\) 得 (1) 的主项加 \(O(NSZ\delta)\)。各中心及其反射均在 \([N/5,4N/5]\)。对固定 \(u\) 的两误差乘积，按 (2) 与 Cauchy 总成本
\[
 \ll (H/h^2)NhL^2=NL^2/\delta .
\]

对主项与误差混合，若只用 Cauchy 会多付一笔。本处使用单位类集合的精确展开。对任意区间 \(K\subset[N/5,4N/5]\)，
\[
 \left|\int_K\sum_{r}\rho_{N-r}E_r(x)\,dx\right|
        \ll \frac{h}{\varphi(d)}\tau(d)\sqrt N L^5 .              \tag{5}
\]
事实上对支撑内素数，条件 \((N-p,d)=1\) 等于
\(\sum_{j\mid d,\ j\mid N-p}\mu(j)\)。若 \((j,N)>1\) 就没有这样的素数；其余类在区间 \(K+ht\) 上用[平移稿 (3)](C-complete-kc-shifted.zh.md) 的 \(t=0\) 版本与特征正交，误差 \(O(\sqrt N L^5)\)。该证明的两个 Perron 端点可取任意位于 \([N/6,5N/6]\) 的实数，模数均至多 \(N\)。对 \(t\) 积分配上 \(h\psi(t)\)；主项一致，因为
\[
 \sum_{\substack{j\mid d\\(j,N)=1}}\frac{\mu(j)}{\varphi(j)}
   =\frac{\#\{r\bmod d:(r,d)=(N-r,d)=1\}}{\varphi(d)} .
\]
这给出 (5)，另一项换反射坐标完全相同。两笔混合项在 \(T_\pm\) 中共计
\[
 \ll Z(d/\varphi(d))\tau(d)\sqrt N L^5\ll ZN^{1/2+o(1)}\ll ZN^{3/5}.
\]
这里保留一项低次幂误差，特别是 \(Z\) 接近 \(N\) 时没有把它当成 \(O(NL\sqrt{SZ})\)。

合起来，两边与主项差的绝对值均至多常数倍的
\[
             NSZ\delta+NL^2/\delta+ZN^{3/5}.
\]
取 \(\delta=\frac1{100}\min(1,L/\sqrt{SZ})\)。由 \(S\ll L\) 和 \(H\ge Z\ge1\) 知 \(h\ge1/100\) 对充分大 \(N\) 成立，且 \(h\le N/800\)。遂得 (1)。

## 4　逐步长的正比例与应用

当 \(Z\ge C L^2\)，对 \(J=[1,2]\) 主项至少 \(SNZ/4\)。选 \(C\) 足够大，因 \(S\ge c_0\)，余项绝对值不超过主项的一半。由[前稿第 4 节](C-complete-kc-step.zh.md)给出的 Selberg 上界及除数展开，
\[
 \sum_{Z\le z\le2Z} B(N+\sigma dz)^2\ll S^2N^2 Z .
\]
该处估计只须 \(dZ\le N/8,\ Z\gg\log N\)，因为 \(p>Z\) 部分用 \(\exp(O(L/Z))\)，其余部分仅用 \(p\nmid d\) 时整除 \(N+\sigma dz\) 只占一个类。扣掉所有 \(B<cSN\) 的点，取 \(c\) 足够小，再用 Cauchy 得 \(\gg Z\) 个剩余点。每个表示的对数权不超过 \(L^2\)，所述点数和表示数均成立。固定正长度 \(J\) 用同一二矩与该区间主项。

**一个单列的用途。** 对充分大整数模数 \(q\)，给定任意类 \(b\bmod q\)，若 \(q\) 偶则要求 \(b\) 偶。取 \(Z=\lceil4C(\log q)^2\rceil\)，在 \([10qZ,10qZ+2q]\) 中取偶整数 \(N\equiv b\bmod q\)。这样的 \(N\) 由奇偶条件存在，且 \(\log N\le2\log q\) 对充分大 \(q\) 成立。用 \(d=q,\sigma=+1\)，可知在 \(O(q(\log q)^2)\) 以内，**每个允许类**均有 \(\gg(\log q)^2\) 个不同偶数，每个均有 \(\gg q\) 个有序双素数表示，且两个素数同阶。这里 \(C\) 是同一个绝对常数，量词对所有类一致。这个结论没有单独指定哪一个整数有解。

**原目标的限制。** 区间收缩为单点时积分为零，(1) 的误差上界大于通常的单点主项。也不能取 \(d=0\)。因此暂时排除的是整批很少表示的等差配置，单个反例仍可能存在。

## 5　材料边界

- 主仓 Dirichlet GRH 采用项目现有口径。扭和与等差主项的使用见[平移稿 §2](C-complete-kc-shifted.zh.md)，本文另用经典显式公式及单位区间零点数，[Chandee、Lee、Liu、Radziwiłł 论文第 3 页](https://www.math.mcgill.ca/radziwill/simple.pdf#page=3)展示本原特征的光滑公式。上文用固定紧支、可变尺度，故在 (4) 重新写出误差。
- 普通步长 \(d=1\) 的存在性与 Selberg 积分有文献先例，见 [Vynohradov，Hexagon 2611.00885](https://hexagonmath.org/pdf/2611.00885#page=1) 的历史和定理 1。其显式常数与本稿的非显式常数不能互换。
- 同余类内最小 Goldbach 数的历史可见 [Mikawa 2000，第 361 页](https://projecteuclid.org/journals/tsukuba-journal-of-mathematics/volume-24/issue-2/On-Goldbach-numbers-in-arithmetic-progressions/10.21099/tkbjm/1496164157.pdf#page=1)。这不是完成该问题的全球查重。本文也没有把另需固定两个加数各自同余类的结果直接当作 (1)。
