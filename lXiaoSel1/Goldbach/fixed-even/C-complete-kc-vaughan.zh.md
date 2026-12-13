# C　粗数上的 Vaughan 恒等式与逐列对数幂精度

采用项目 Dirichlet GRH、[KC 标记稿第 1 节](C-complete-kc-marked.zh.md) 的 Thm26BilinearV2 输入及 [逐列稿 §2](C-complete-kc-columns.zh.md) 的整数除数和估计。给出一条直接提取真素数的推导，在标记数按精度预先选择时，将逐列绝对误差压至任意指定对数幂。计数使用真实的素数对数权。这里没有使用逐列稿的合数盒恢复或平方上权。

## 1　结论与量词

令 \(N\) 为充分大偶数，\(L=\log N,\ I=[N/4,3N/4]\)。取固定 \(0<\alpha<\beta<1/2\)，取原稿的 \(k\) 条带
\[
 L^\alpha\le\lambda_i\le L^\beta,\qquad
 \lambda_{i+1}\ge7\lambda_i,\qquad
 e^{\lambda_i}<p_i\le e^{2\lambda_i},\quad p_i\nmid N .
\]
令 \(\mathcal A\) 为所有 \(a=\prod_i p_i\) 的集合，\(V=\sum_{a\in\mathcal A}1/a\sim(\log 2)^k\)。对任意实子区间 \(J\subset I\)，置
\[
 K_z(J)=\#\{a\in\mathcal A:N-az\in J\},\qquad
 T_z(J)=\sum_{\substack{a\in\mathcal A\\N-az\in J\ {\rm prime}}}
                    \log(N-az).
\]
对每个固定 \(D>0\)，存在 \(k_0=k_0(\beta,D)\)，使每个固定 \(k\ge k_0\) 都有
\[
 \boxed{\displaystyle
 \sum_{\substack{z\ge1\\(z,N)=1}}
        |T_z(J)-K_z(J)\mathfrak S_{Nz}|
       \ll_{D,\alpha,\beta,k} NL^{-D}.}                          \tag{1}
\]
对 \(J\) 和合法带一致。这里 \(\mathfrak S_n\) 是 \(2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,p\mid n}(p-1)/(p-2)\)。亦可在上述 \(\lambda_i\) 的下限处改取 \(B\log L\)，其中 \(B\) 在 \(D,\beta,k\) 之后充分大，见第 5 节。未断言同一个 \(k\) 可承担无限精度。

写
\[
 \mathcal B_F(c;J)
 =\sum_{a\in\mathcal A}\sum_{\substack{z\ge1,\ (z,N)=1\\x=N-az\in J}}
                       c(z) F(x),\qquad |c|\le1.
\]
要证其在 \(F=\Lambda\) 时等于 \(\sum_{(z,N)=1} c(z)K_z(J)\mathfrak S_{Nz}\) 加所述误差。因为 \(x\) 为真素数幂 \(p^j,\ j\ge2\) 的总代价至多
\(\sum_{p^j\le N,j\ge2}\log p\cdot\max_{n\le N}\tau(n)\ll N^{1/2+o(1)}\)，最后按误差选择列相位即可。

## 2　粗数函数与 Möbius 消去

取 \(\zeta=(1+\beta)/2,\ Z=\exp(L^\zeta),\ U=N^{1/10}\)。设
\[
 \mathcal P=\{p\le Z\}\cup\{p:p\mid N\},\qquad
 r(n)=1_{\forall p\mid n,\ p\notin\mathcal P},\qquad
 V_r=\prod_{p\in\mathcal P}(1-1/p).
\]
这里 \(r\) 完全乘法，\(r(1)=1\)。置
\(\mu_r=r\mu,\ \Lambda_r=r\Lambda,\ \log_r(n)=r(n)\log n\)。
对 \(y\ge U/2\)、任意固定 \(C,E>0\)，模 \(q\le L^C\) 任意 Dirichlet 特征有
\[
              \sum_{d\le y}\mu_r(d)\chi(d)
                        \ll_{C,E} y(\log y)^{-E}.               \tag{2}
\]
先对普通 \(\mu\) 使用 [Davenport 估计，见 He–Huang (1.2)](https://www.impan.pl/shop/en/publication/transaction/download/product/91740?download.pdf=#page=1)，把模 \(q\) 的周期函数展开成加法特征，至多损 \(q\)。再用
\(\mu_r=\mu*1_{\mathcal S}\)，其中 \(\mathcal S\) 为全部素因子在 \(\mathcal P\) 中的整数，含 1。置 \(\sigma=1/\log Z\)。有
\[
 \sum_{s\in\mathcal S}s^{-1+\sigma}
   =\prod_{p\in\mathcal P}(1-p^{-1+\sigma})^{-1}\ll L^{O(1)} .
\]
对 \(p\le Z\) 用 \(p^\sigma\le e\) 和 Mertens，对 \(p>Z,\ p\mid N\) 用 \(O(L)\) 个素因子及 \(p^{-1+\sigma}\le e/Z\)。卷积中 \(s\le\sqrt y\) 可用普通 Möbius 和的任意节省，\(s>\sqrt y\) 相对成本至多 \(L^{O(1)}y^{-\sigma/2}\)。因 \(\log y\gg L\)，此界比任意固定 \((\log y)^{-E}\) 小，证明 (2)。

由 (2) 取 \(q=1\) 和分部求和，对任意固定 \(E\) 得
\[
 S_0:=\sum_{d\le U}\frac{\mu_r(d)}d\ll_E L^{-E},\qquad
 S_1:=\sum_{d\le U}\frac{\mu_r(d)\log d}d
                          =-V_r^{-1}+O_E(L^{-E}).               \tag{3}
\]
为看常数，对每个 \(N\) 固定有限的 \(\mathcal P\)。在实数 \(s>1\) 有
\(\sum_d\mu_r(d)d^{-s}=\zeta_{\rm Riemann}(s)^{-1}
 \prod_{p\in\mathcal P}(1-p^{-s})^{-1}\)。
在 1 的值和导数分别为 0、\(V_r^{-1}\)。由 (2) 在 \(y\ge U\) 上的统一界，原级数及导数级数可取 \(s\downarrow1\)，两条尾均有任意对数幂节省。

## 3　双线性项只需一个 Möbius 因子

写 \(f_{\le U}=f1_{n\le U},\ f_{>U}=f-f_{\le U}\)。由 \(\mu_r*r=\mathbf 1_{\{1\}}\) 与 \(\log_r=\Lambda_r*r\)，有恒等式
\[
 \begin{aligned}
 \Lambda_r={}&(\mu_r)_{\le U}*\log_r+(\Lambda_r)_{\le U}\\
 &-(\mu_r)_{\le U}*(\Lambda_r)_{\le U}*r
                +(\mu_r)_{>U}*((\Lambda_r)_{>U}*r).
 \end{aligned}                                                   \tag{4}
\]
这从 \(\mu_r*\log_r\) 分开两段，并对长段展开 \(\log_r\) 即得。第二项在 \(I\) 为零。在 \(\mathcal B\) 内 \(x\) 自动与 \(N\) 互素，真素数 \(x>Z\)，故将 \(\Lambda\) 换为 \(\Lambda_r\) 只需付前述素数幂误差。

最后一项定义
\[
        \alpha_m=(\mu_r)_{>U}(m),\qquad
        \beta_n=((\Lambda_r)_{>U}*r)(n).
\]
有 \(|\alpha_m|\le1,\ 0\le\beta_n\le\sum_{e\mid n}\Lambda(e)=\log n\)。两列均与 \(N\) 互素且大于 \(U\)，第一列只在 \(P^-(m)>Z\) 上有值。取 KC 系数指数 \(C=1\)，节省指数 \(D_*=10D+200\)。由原声明依次取得 \(A_0,A_1,k_0\)，再对固定 \(k\ge k_0\) 取得 \(B_0\)。在第一列用 (2) 取 \(C=A_0\)，截段与插入 \(m^{it}\) 仅多付 \(O(1+|t|)\)，所以满足 \(|t|\le L^{A_1}\) 的第一条扭和要求。另一条扭和仍由 [标记稿 §1](C-complete-kc-marked.zh.md) 的项目 GRH 输入给出。没有将含有许多除数的系数强行截顶到某个在 \(A_1\) 之后才选的对数幂。

为处理 \(mn\in J\)，在两轴倍长段内按相对宽度 \(\ll L^{-s}\) 分成整数矩形，\(s=\lceil2D+30\rceil\)。共 \(O(L^{2s+2})\) 个。每个内格两轴倍长基点大于 \(N^{1/11}\)，乘积在 \([N/16,N]\)，整格 \(mn\le3N/4\)，符合原声明对子区间的要求。边界格的总贡献用
\[
 L\sum_{x\ {\rm 近端点}}\tau(x)\tau(N-x)
      \ll L\sqrt{(NL^{-s}+1)N L^{15}}\ll NL^{-D-2}.
\]
这里 \(x\) 到两个端点之一的距离为 \(O(NL^{-s})\)，并用 \(\sum_{n\le N}\tau(n)^4\ll NL^{15}\)。这类除数矩由 \(\tau(n)^j\le\tau_{2^j}(n)\) 和调和和得到。内格合计误差 \(O(NL^{2s+2-D_*})\)，其中 \(V\asymp_k1\) 的归一化已乘回。故 (4) 最后一项的 \(\mathcal B\) 为 \(O(NL^{-D-2})\)。

## 4　短除数项的低频只有一个主常数

在 \(I\) 上剩余两项为
\[
  r(x)\left(
     \sum_{\substack{d\le U\\d\mid x}}\mu_r(d)\log(x/d)
    -\sum_{\substack{d,e\le U\\de\mid x}}\mu_r(d)\Lambda_r(e)
        \right).                                                \tag{5}
\]
因 \(d,e\) 已无 \(\mathcal P\) 内的因子，余因子的 \(r\) 可以放在 \(x\) 上。若 \(e\) 为真素数幂或 \((d,e)>1\)，则 \(p^2\mid x\) 对某个 \(p>Z\) 成立。这样的整数至多 \(O(N/Z)\)，即使带有 (5) 的权和标记重数，总成本仍为 \(O_E(NL^{-E})\) 对任意固定 \(E\) 成立。可用 Cauchy 与上节的除数矩，不能直接用 \(N^{o(1)}\) 吞掉 \(Z\)。故第二和只保留 \(e\) 素数且 \((d,e)=1\)。

令 \(\mathcal P_0=\{p\le Z:p\nmid N\}\)。在当前支撑上把 \(r(x)\) 换为
\[
   \sum_{\substack{f\mid x,\ f\mid\prod_{p\in\mathcal P_0}p\\
                    \omega(f)\le j}}\mu(f),\qquad
                          j=\lceil C_j\log L\rceil.
\]
对所需的任意对数幂精度取固定 \(C_j\) 充分大。截断误差绝对值由下一阶的非负和 \(E(x)=\binom{\#\{p\in\mathcal P_0:p\mid x\}}{j+1}\) 控制，\(\sum E(x)\ll N(\sum_{p\le Z}1/p)^{j+1}/(j+1)!\)。再用 \(E(x)\le\tau(x)\)，
\[
 \sum_{x\in I} E(x)\tau(x)^2\tau(N-x)
 \le\Big(\sum E(x)\Big)^{1/2}
        \Big(\sum_{x\in I}\tau(x)^5\tau(N-x)^2\Big)^{1/2},
\]
后一个和仅为 \(N\) 乘固定对数幂。故含 \(\log x\) 的有号误差也能支付。

余下整除模数为 \(df\) 或 \(def\)，均平方自由且与 \(N\) 互素，最大 \(U^2 Z^j\le N^{1/4}\) 对充分大 \(N\) 成立。把 \(\log(x/d)=\log x-\log d\) 分开，用
\(1_{m\mid x}=m^{-1}\sum_{t\mid m}c_t(x)\) 展开，\(c_t\) 是 Ramanujan 和。三组系数都满足 [逐列稿 (3)](C-complete-kc-columns.zh.md) 的 \(|b_t|\ll L^{C'}\tau(t)^{C'}/t\)，\(C'\) 为绝对常数。事实上 \(t\) 的素因子至多有 \(3^{\omega(t)}\) 种分配给 \(d,e,f\)，每个轴对相应倍数的倒数和至多为 \(O(L)\) 除以所分配的因子。故可用该稿 (4)，绝对误差指数取 \(D+10\)，截在 \(R=L^{D_0}\)。该式对 \(J\subset I\) 仍然一致，低频只需第一枚标记在某个子区间的计数，高频的行支撑仍是区间。含 \(\log x\) 的项对移动截点分部求和，至多多付 \(O(L)\)。

对 \(t\le R\)，只能 \(t\mid f\)，因为其余两轴无 \(Z\) 以下的素因子。记
\[
  V_0=\prod_{p\in\mathcal P_0}(1-1/p),\qquad
  g=N/\varphi(N),\qquad V_0=gV_r .
\]
对平方自由 \((t,N)=1\) 的 \(t\)，截断 \(f\) 的局部系数是
\[
           \sum_{f:\ t\mid f}\mu(f)/f
                 =V_0\,\frac{\mu(t)}{\varphi(t)}
                       +O_E(L^{-E}).
\]
先选所需的 \(D_0,E\)，再令 \(C_j\) 足够大以吸收 \(j-\omega(t)\) 处的阶乘尾。增加 \(C_j\) 不影响 \(C'\)，也不改变 \(N^{1/4}\) 的支撑。余下 \(d,e\) 的系数，计入 (5) 的符号，为
\[
  S_0\log x-S_1-
       S_0\sum_{e\le U}\Lambda_r(e)/e+O(L^3/Z)
      = V_r^{-1}+O_E(L^{-E}) .                                 \tag{6}
\]
这里补回 \(e=p^j,\ j\ge2\) 或 \(e=p\mid d\) 后的倒数权误差，按 \(p>Z\) 后的 \(p^{-2}\) 尾及调和和计费。最后用 (3)，含 \(\log x\) 的部分本身已有任意节省，因此无需把 \(\log x\) 当成常数。

于是 (5) 的总低频系数为
\(g\mu(t)/\varphi(t)\) 加任意固定对数幂小误差。逐列稿 (4) 再乘 \(\mu(t)c_t(z)/\varphi(t)\)，故主项正是
\[
 g\sum_{\substack{t\le R\\(t,N)=1}}\frac{\mu^2(t)c_t(z)}{\varphi(t)^2}.
\]
由该稿 (5)，该和补全为 \(\mathfrak S_{Nz}\)。补尾的绝对总价 \(O(g V N R^{-1/2})\)，用正整数上 \(\sum_{z\le N/a}|c_t(z)|\le (N/a)\tau(t)\) 即可。选足 \(D_0\)，得到 (1)。

## 5　参数次序与直接应用

若改用多对数起始带，固定 \(D,\beta,k\) 及原 KC 给出的 \(A_0,A_1,B_0\) 后，先按第 4 节确定 \(D_0\)，再令 \(B\) 足大。与 [小商稿 §2](C-complete-kc-small.zh.md) 同样，\(B\ge B_0,\ B>4A_1+10\) 支付主仓要求的特征和。逐列稿 (4) 中，低频单位类误差用 \(L^{-B/2+O(1)}\) 支付所需的 \(D_0\) 对数幂，非平凡行内折叠因子至少 \(L^B\)，而 Gram 的倍长段下限至少为 \(L^{kB}/2\)。这些条件对固定 \(D_0\) 和 \(k\) 都只要求 \(B\) 大于某个固定常数。没有把 \(B\) 反过来用于挑选 \(k\)。

对 [投影稿](C-complete-kc-projection.zh.md) 的 \(\mathcal R\) 及 \(\pi\)，也有下列强化。对每个预定 \(D>0\)，在 (1) 先取 \(D+3\)，据此选 \(k\)，用幂对数起点 \(\lambda_1\ge L^\alpha\)，或进一步选足多对数下限 \(B\log L\)。则
\[
 \boxed{\displaystyle
 \sup_{|f|\le1}\left|
   \sum_{\substack{m\in I\cap\mathcal R\\(m,N)=1}}
        f(\pi(m))
        \big(1_{\mathbb P}(N-m)\log(N-m)-\mathfrak S_{Nm}\big)
             \right|\ll_D NL^{-D}.}                              \tag{7}
\]
常数还依赖已选固定参数。确实按投影稿第 2 节以 \(C_G(z)=f(\pi_G(z))/R(\pi_G(z))\) 求和，实际分解数与分母仅在含带内平方处不同，总代价 \(\ll NL\sum_{p\ge L^B}p^{-2}\)。模型的 \(\mathfrak S_{Nz}\) 与 \(\mathfrak S_{Naz}\) 的相对差至多 \(O_k(L^{-B})\)，本稿中带数的 \(k\) 次幂至多 \(O_k((\log L)^k)\)。这些均可吸收。式 (7) 为双侧绝对估计，不再含固定相对 \(\epsilon\) 项。

这项精度只在有 \(k\) 个分离非空带时有效。在 \(\mathcal R\) 外分母 \(R=0\)，没有可供 (7) 求和的分解。特别地，若 \(m\) 是 \(I\) 内的真素数，则它不属于 \(\mathcal R\)。因此这里没有证明指定偶数为两素数之和。
