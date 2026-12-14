# R92 LD23 · 两个互补核的真混合消去、四象限，以及所有实阶版

沿 [LD17](dual.md)–[LD22](half.md) 原样本，\(h=\pm2\) 分别固定，\(I=(X,2X], L=\log X,\ell=\log L,\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}), H=\mathfrak S X/L^2\)，
\(\langle A,B\rangle=H^{-1}\sum_{n\in I}A(n)B(n+h)\)。输入是真实整数，不是把 h 平均。前两节的消去不用 Hughes 定理，只有 §3 下半的四象限数值引用 LD22。仅为项目内结果，不断言优先性。

## 1. 互补指数核

对 \(t,u\ge1\)，置
\[
 J_t(n)=\sum_{dq=n}\mu(d)e^{-t\log_n q},\qquad
 M_u(n)=\sum_{d\mid n}\mu(d)e^{-u\log_n d}
        =\prod_{p\mid n}(1-p^{-u/\log n}).
\]
前者与 LD22 一致；后者的实指数已代入 \(u/\log n\)，与 LD21 中以**固定指数**标记的 M 区分。若 \(K_t=|J_t|\)，则
\[
      J_t=(-1)^{\omega(n)}K_t,\qquad
      K_t=e^{-t\log_n(n/\operatorname{rad}n)} M_t .
\]
重数引起的指数差不能逐点忽略。在两个分别向相反方向赋幂的除数权之间，有
\[
 \boxed{\quad
      |\langle J_t,M_u\rangle| \ll_A
       tu\big(e^{-t/4}+e^{-u/4}+L^{-A}\big),
          \qquad 1\le t,u\le L,\quad A>0 .\quad}                    \tag{1}
\]
**不能删掉 \(L^{-A}\)**，常数依 A；此式包含所有偶数与重素。注意 (1) 不是双 J 式。

证明。沿 LD18 的 \(R_a=\sum_{d\mid n}\mu(d)(a-\log_n d)_+\) 有逐点恒等式
\[
 \begin{split}
 J_t&=t^2\int_0^1 e^{-t(1-a)}R_a\,da-tC_1,\\
 M_u&=u^2\int_0^1 e^{-ub}R_b\,db+ue^{-u}C_1,\qquad C_1=R_1 .
 \end{split}                                                       \tag{2}
\]
事实上对 \(0\le x\le1\)，第一核作用于 \((a-x)_+\) 得 \(e^{-t(1-x)}-1+t(1-x)\)；第二核得 \(e^{-ux}-e^{-u}-ue^{-u}(1-x)\)。常数项由 \(\sum_{d\mid n}\mu(d)=0\) 去掉，要求 \(n>1\)。

对 \(0\le b\le.49,\ .5\le a\le1\)，有
\[
             \langle R_a,R_b\rangle=\langle C_1,R_b\rangle+O_A(L^{-A}),
   \qquad    |\langle R_a,R_b\rangle|\ll1\quad(0\le a\le1,\ b\le.49).
                                                                    \tag{3}
\]
确实 [LD19 (1)](complement.md) 可在所有这些点把真式换成 [LD18 §3](corner.md) 的 \(Z_X^*(a,b)\)，且其 (6) 统一有界。在 \(a\ge.5\) 内容易看清**零频相消**：对每个方自由 e，奇 e 对应
\(N_e(a\log x)/(e\log x)\)，偶 e 对应
\((N_e(a\log x)-N_e(a\log x-\log 2))/(e\log x)\)。[LD19 §2 (3)](complement.md) 一致把所有 N 换成 \(e/\phi(e)\)，对 e 的调和和及 H 归一只付固定对数幂，故误差任意。两个 \(a=1\) 与 \(a\ge.5\) 主项在每个 e 内相同。由 (2) 中第一轴，\(1\le t\le L\)，得到
\[
      |\langle J_t,R_b\rangle|\ll_A t(e^{-t/2}+L^{-A})
                          \qquad(0\le b\le .49).                   \tag{4}
\]
这里把常数 \(C_1\) 抽出后剩 \(-te^{-t}\langle C_1,R_b\rangle\)；下半 a 也只有 \(te^{-t/2}\) 价。高 b 区不可照搬 (4)。

## 2. 高 b 的积分只费 t，不费 \(t^2\)

令 \(N(v)=(\int_0^1|R_b(v)|^2db)^{1/2}\)，用 LD21 §3 的
\[
 B_t(n)=\prod_{\substack{2<p\le \exp(10^{-5}L/t)\\p\mid n}}
                \frac{2t\log p}{L}\ \in[0,1] .
\]
断言对 \(t\ge1\)
\[
 \langle B_t,N\rangle\ll \min(t,L),\qquad
 \langle B_t,C_1\rangle\ll \min(t,L).                               \tag{5}
\]
后者由 [LD21 (4)](edge.md) 与素幂计数。前者把 [LD17 §2](dual.md) 的左端筛换成 LD21 的独立随机禁根。为明示真实样本中两端同时的代价，给出细节。

右端 \(m=n+h\) 照 [LD20 §2](moving.md) 包括偶数，只将奇小素列入 r。令 \(\kappa=10^{-5},\ w_i=2^{-i}\kappa L/8\)，取使 \(r=\prod_{2<p\le e^{w_i},p\mid m}p\le X^\kappa\) 的首层，在 \(w_i\asymp L^{1/20}\) 终止；仍无合格层用 LD17 的 Rankin 与除数矩，因 \(B_t\le1\) 只费 \(o(1)\)。写 \(w=w_i,z=L/w\)。若 \(i>0\)，从上层新素中按序取 f 至 \(X^\kappa<rf\le X^{5\kappa/4}\)，首层 \(f=1\)。LD17 §2 的 \(J_w(r)\) 此处记为 \(A_w(r)\)，**不是**本稿的有号 \(J_t\)，有
\[
  N(m)\ll2^{2z}A_w(r),\qquad
  \sum_r\frac{G_*(r)r^{D/w}}r A_w(r)\ll_D1,\qquad
  G_*(r)=\prod_{p\mid r}\frac p{p-2}.
\]
给定 r,f，先要求 \(rf\mid m\)，右端在其余奇素上排除 \(p\le e^w\) 的零根。左端独立地按 \(B_t\) 禁止 n 的部分零根。两侧共用同一整数，奇素处两个根不同；略掉 \(p\mid rf\) 的禁令，至多付 \(G_*(rf)\)。按 LD21 §3 在每个随机选择下先上筛（最大截点 \(X^\kappa\)，每次取整足够），再还期望，故
\[
  \sum_{\substack{n\in I\\\text{右端给定 }r,f}}B_t(n)
       \ll \frac{X G_*(rf)}{rf\,w}\min(1,t/L).
\]
对 f 的带和 \( \sum_f G_*(f) f^{D/w}/f\ll_D1\)。\(i>0\) 插
\((rf/X^\kappa)^{D/w}\)，求和除 H 后每层至多
\(O_D(\min(t,L)\, z\,2^{2z}e^{-1_{i>0}\kappa D z})\)。取 \(D\kappa>3\) 即证 (5)。

由 \(|J_t|\le B_t\) 和 (5)，
\[
     \int_0^1|\langle J_t,R_b\rangle|db+|\langle J_t,C_1\rangle|
              \ll t .
\]
故 (2) 第二轴的 \(b>.49\) 及端点项总费 \(\ll t(u^2e^{-.49u}+ue^{-u})\)。余 b 用 (4)，共得 (1)。这一步若只用 \(N(n)N(m)\) 给的 \(L^2\) 一致界就会损失 \(\sqrt t\)。

## 3. 一阶导数的四象限分离

对 \(a,b\in[0,1/2]\) 沿 [LD21](edge.md) 用
\(U_a=(C_{1+a}-C_1)/a,\ D_a=|U_a|\)，在零处取导数；\(W_a=\int_1^L t^{-1-a}dt\)。则有
\[
         |\langle U_a,D_b\rangle|+
         |\langle D_a,U_b\rangle|\ll 1+W_a+W_b .                      \tag{6}
\]
证明。按 LD21 (2) 及 (3) 以 \(1_{\omega\ge2}J_t\) 与 \(1_{\omega\ge2}K_u\) 作两轴。在 \(1\le t,u\le L\)，从 (1) 到这两核再付
\(O(t+u+tu^2/L)\)：去任一端素数用 LD21 (4)，高次幂可略；第二端空位 \(m/\operatorname{rad}m>1\) 用 LD21 §4 所列 \(p^2\mid m\) 一素上价，按 (4) 的 B 因子估第一轴即可。因 (1) 可任取 \(A=3\)，此区总价
\(\ll tu(t^{-1}+u^{-1}+u/L)\)。各执 \(t^{-2-a},u^{-2-b}\) 积分得到 (6)；外区同 LD21 §5。反向同证。**未作有号的跨 n 绝对值化**；\(D_b\) 仅在第二端去掉符号。

取 \(U=U_0\)，\(Q=\langle U,U\rangle\)。对 \(\sigma,\tau\in\{-1,1\}\) 有
\[
 \langle(\sigma U)_+,(\tau U)_+\rangle
       =\tfrac14(\ell^2+\sigma\tau Q)+O(\ell).
\]
这是 \((\sigma U)_+=(D_0+\sigma U)/2\)、(6) 与 LD21 (1) 的直接展开。故再由 [LD22 (2)](half.md)（以 Hughes v1 定理 2 为输入），每象限都满足
\[
  (\tfrac18-o(1))\ell^2
       \ \le\ \langle(\sigma U)_+,(\tau U)_+\rangle
       \ \le\ (\tfrac38+o(1))\ell^2 .                               \tag{7}
\]
同乘积符号的两个象限相差 \(O(\ell)\)。这是真整数事件的加权价；非孪生结论，也不声称每一固定 \(\omega\) 格占正比。

## 4. 附用：LD20 的阶数不必跳过 (1,2)

[LD20](moving.md) 的 (1)–(3)、(5)、(7) 及相应极限现在对所有实数 \(k,j\ge1\) 成立。仅需补证该文 (3) 的零频转移。若 \(1<k<2\)，写 \(a=k-1\)。从 LD21 §2 得
\[
 |C_k|\le1_{\omega=1}+a c_a\int_0^\infty
                 \widetilde K_t\,t^{-2-a}dt,\quad
 c_a=(1+a)/\Gamma(1-a).
\]
后式虽在 LD21 只用到 \(a\le.5\)，积分分部在 \(0<a<1\) 全有效。且
\[
 a c_a\ll a(1-a),\qquad
 \int_0^\infty b(t)t^{-2-a}dt
     \le \frac1{1-a}+\frac1a,\quad
 b(t)=t^2\ (t<1),\quad b(t)=\min(t,L)\ (t\ge1).
\]
故由 (5) 及 LD21 (4)–(5)，有一致的
\[
           \langle |C_k|,N\rangle\ll1,\qquad
           \langle |C_k|,|C_j|\rangle\ll1\quad(1\le k,j<2).
\]
第一式用 \(1_{\omega=1}\ll B_1\) **仅在真素上**，其余合数素幂按 \(\tau\) 的逐点上界舍掉，且 \(\widetilde K_t\le t^2 B_1\) 对 \(t<1\)。后一式可直接用双核绝对上包。\(k=1\) 同理直接用真素及合数素幂。

现在，对 \(1\le k<2,\ j\ge2\) 在 LD20 §2 先积 a 的全部范围（或取 \(a=1\) 原子）。\(b\le.5-\delta\) 于各 a 已获任意逆对数省，\(w_k(a)\) 的总质量只是 k。其余 b **先**积出 \(C_k\) 后再取绝对值，得到上述第一式，另算零频由 LD18 (6) 统一有界。故所费 \(O_\delta(j^2(.5+\delta)^{j-2})\) 可归入 E。若两阶都小于 2，E 有正下界，用上述第二式和零频上包即够。超 \(L^2\) 的截断理由不变，因为 \(|C_k|\le\tau\) 总成立；LD20 §3 逆对数展开已对所有 \(k,j\ge1\) 证明。此延伸在 \(k,j\approx1\) 仅有常数误差，不替代 §3 的精细差分。

复核入口：[quadrants_check.py](quadrants_check.py)。只检查 (2) 的有理折线化、四符号代数和小样本，未用实验替代无穷估计。
