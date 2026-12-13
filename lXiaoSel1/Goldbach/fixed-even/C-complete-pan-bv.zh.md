# C　真素数乘积在指定反射余类上的模数均值

本稿从 [模数匹配稿](C-complete-pan-match.zh.md) 与 [交叉项稿](C-complete-pan-cross.zh.md) 抽出一个独立命题。无需再拆模数。在大于平方根的乘积因子长度 \(V\) 达到 \(X^{37/72-\epsilon}\) 以前，模数上限可取 \(V\) 除以固定的对数幂。此处的余类是单个指定的 \(X\bmod q\)。不需要对反射中心 \(X\) 求平均，也不对每个模数独立选取不同余类。

## 1　命题

取 \(X\) 正整数趋于无穷，\(L=\log X\)，固定 \(j\ge1,\ 0<\epsilon<1/72\)。假定
\[
 \sqrt X\le V\le X^{37/72-\epsilon},\qquad
 MV\asymp X,\quad m\in[M,1.01M],\quad n\asymp V,
 \quad mn\le3X/4
\]
在所取的独立区间上成立。令 \(|\alpha_m|\le\tau(m)^j,\ |\beta_n|\le\tau(n)^j\)，且 \(\beta_n\) 支撑于平方自由数。仅第二列要求下列 Siegel–Walfisz 型条件。对任意固定 \(B_0,A_0>0\)，每个非主原始特征 \(\chi\bmod d,\ d\le L^{B_0}\)，及任意 \(u\le X^2\)，有
\[
 \sum_{(n,u)=1}\beta_n\chi(n)\ll_{A_0,B_0} V L^{-A_0}.
 \tag{1}
\]
对给定第二列只需它本身满足 (1)。若希望结论对子区间一致，则相应截断的各列都要一致满足 (1)。

对任意 \(A>0\)，取充分大的固定 \(B\)，则
\[
 \boxed{\displaystyle
 \sum_{\substack{q\le V/L^B\\(q,X)=1}}\tau(q)^j
 \left|\sum_{m,n}\alpha_m\beta_n
 \left(1_{mn\equiv X\bmod q}-\frac{1_{(mn,q)=1}}{\varphi(q)}\right)\right|
 \ll X L^{-A}.}\tag{2}
\]
常数和 \(B\) 可依赖 \(A,j,\epsilon\)、尺度常数及 (1) 所给的常数。这里只给出对固定 \(\epsilon\) 的结论。长度上端 \(37/72\) 本身未取到。

真素数指标满足 (1)，任意子区间亦然，因为 Siegel–Walfisz 给出非主特征的素数和，另去掉 \(p\mid u\) 最多 \(O(L)\) 项。更一般地，若
\(\beta_n=\sum_{pt=n,(p,t)=1}c_t 1_{p\in J_p}\)，其中 \(p\) 是尺度 \(B'\ge X^\xi\) 的素数、\(\xi>0\) 固定，\(J_p\) 是该尺度内任意区间，\(t\asymp V/B'\) 平方自由，\(|c_t|\le\tau(t)^{j-1}\)，亦满足条件。固定 \(t\) 后去掉 \(p\mid tu\) 至多 \(O(L)\) 项，区间还可与 \(pt\) 的任意子区间相交，再以 \(\sum|c_t|\ll(V/B')L^{O_j(1)}\) 累计即可。这里调用的是普通固定对数模数的经典 Siegel–Walfisz，不把它假设到 \(V/L^B\)。

## 2　平方根以下

取 \(Q_0=X^{1/2}L^{-B_2}\)，先证 \(q\le Q_0\) 段。可先去掉 \(\tau(q)>L^{B_1}\) 的模数。实际计数额外插入 \(\tau(q)L^{-B_1}\) 后，用 \(q\mid X-mn\ne0\) 和
\[
 \sum_{m,n}\tau(m)^i\tau(n)^i\tau(X-mn)^i
 \ll_i X L^{O_i(1)}
\]
控制，后式按 \(mn\) 合并并用 Cauchy。均值用 \(1/\varphi(q)\le\tau(q)/q\) 及调和除数矩。两者合计 \(O(X L^{-B_1+O_j(1)})\)。

其余 \(q\) 由特征正交消去主特征，按导子 \(d>1\) 分组。令 \(T=L^{B_3}\)。\(d\le T\) 时对 \(\beta\) 用 (1)，取 \(u=q\)，对 \(\alpha\) 用绝对和。每模这样的特征最多 \(T^2\) 个，任意对数节省足以支付。\(d>T\) 时写 \(q=d\ell\)，则两列分别附加 \((m,\ell)=1,\ (n,\ell)=1\) 后可用原始特征。将 \(\tau(q)^j/\varphi(q)\) 放大为 \(L^{(j+1)B_1}/(d\ell)\) 后，固定 \(\ell\)、\(d\asymp D\)，由 Cauchy 与乘法大筛，除 \(1/\ell\) 和固定对数幂以外的上界为
\[
 \frac{\sqrt{(D^2+M)M(D^2+V)V}}D
 \ll X\left(\frac D{\sqrt X}+\frac1{\sqrt M}+
                         \frac1{\sqrt V}+\frac1D\right).
\]
乘法大筛的所需形式见模数匹配稿第 3 节。累计全部 \(\ell\le Q_0\) 和二进段只付对数幂。先定 \(B_1\)，再定 \(B_2,B_3\)，使合计满足 (2)。

## 3　大于平方根附近的模数

对 \(Q_0<q\le V/L^B\) 的二进段 \(q\asymp P\)，取 \(P\) 为段左端，令 \(\gamma_q\) 为 \(\tau(q)^j\) 乘适当单位复数，从而把绝对值移出。按模数匹配稿将 \(r=1\) 固定，外层对 \(q,m\) 作 Cauchy，平方范数乘积 \(\ll PM L^{O_j(1)}\)。内层只须对任意预定的 \(A'>0\) 证明
\[
 \sum_{\substack{q\asymp P\\(q,X)=1}}\sum_m W(m/M)
 \left|\sum_{(n,q)=1}\beta_n
 \left(1_{m\equiv X\bar n\bmod q}
       -1_{(m,q)=1}/\varphi(q)\right)\right|^2
 \ll \frac{MV^2}{P} L^{-A'} . \tag{3}
\]
固定 \(W\) 支撑在 \([.95,1.05]\)，非负且在 \([1,1.01]\) 上至少为 1。扩张后仍 \(mn<X\)。这只对平方作主控，不改变原始硬截断。与原稿相比，此处允许 \(V/P\) 只大一个对数幂。以下检查全部变更，误差以 \(MV^2/P\) 为单位。

### 零频

两个原始进程的 CRT 零频加交叉项及两均值积的主项恰为
\[
 \frac{M\widehat W(0)}q
 \left(1_{n_1\equiv n_2\bmod q}-\frac1{\varphi(q)}\right)
 \qquad ((n_1n_2,q)=1).
\]
设 \(E(q,a)\) 为 \(\beta_n\) 在单位类 \(a\) 上的和减去单位类平均。对任意固定 \(A''>0\)，有
\[
 \sum_{q\asymp P}\sum_{a\bmod q}^{*}|E(q,a)|^2
 \ll V^2 L^{-A''}
       +L^{C}(PV+V^2/L^{B_5}),\tag{4}
\]
其中 \(C\) 只依赖 \(A'',j\)，\(B_5\) 可在 \(C\) 确定后任意选大。具体地，先用
\(\sum_a^*|E(q,a)|^2\ll (V^2/q)L^{O_j(1)}\)
和调和除数矩去掉 \(\tau(q)>L^{B_4}\) 部分，\(B_4\) 只依赖 \(A'',j\)。其余按特征正交，大于 \(L^{B_5}\) 的原始导子用匹配稿 (5) 的反演、大筛。反演 Cauchy 的 \(\tau(q)\) 与 \(q/\varphi(q)\) 合计只付 \(L^{2B_4}\)。具体地，写反演的额外因子为 \(s\mid q,\ (s,d)=1\)，按 \(d\asymp D\) 的原始导子求和，每段的成本至多
\[
 L^{2B_4+O_j(1)}
 \sum_{s\ll P/D}\frac{\tau(s)^{2j}}s
 \left(\frac{D V}{s}+\frac{V^2}{D s^2}\right),
\]
足给 (4)。较小导子直接用 (1) 取 \(u=q\)，无须进行反演。固定 \(A''\) 充分大后，取 \(B_5,B\) 充分大，即由 (4) 和 \(P/V\le L^{-B}\) 得零频任意对数小。

### 两交叉项与均值积

两均值积的取整误差相对为 \(O(M^{-1} X^{o(1)})\)。交叉项按交叉项稿第 2 节，此处只有 \(\ell=1\)。对 \(m\) 作 Poisson 后，在 \(d=\log P/\log X,\ v=\log V/\log X\) 下，非零频成本相对为 \(O(X^{\max(e_1,e_2)-1+o(1)})\)，其中
\[
 \begin{aligned}
 e_1&=.15+.7(d+v)+.25\max(d,v)
      \le .15+1.65\cdot37/72<1,\\
 e_2&=.875(d+v)+.125\max(d,v)
      \le 1.875\cdot37/72<1 .
 \end{aligned}
\]
外部 \(B(q)/\varphi(q)\) 的尺度 \(V/P\) 已计入相对代价，见交叉项稿的 \(c_{k,1}\)。该步有固定幂节省。

### 原始进程减自身零频

相等 \(n_1=n_2\) 时，真计数由第 2 节固定阶矩控制，总成本 \(O(MV L^{O_j(1)})\)。原始零频也满足此界，因 \(\sum_{q\asymp P}1/q\ll1\)。相对成本为 \((P/V)L^{O_j(1)}\)，故 \(B\) 足够大即可。

若 \(n_1\ne n_2\)，记 \(h=(n_1,n_2)\)，\(G=X^{\epsilon/100}\)。当 \(h>G\) 时，固定 \(m,n_1\) 后 \(q\mid X-mn_1\ne0,\ h\mid n_1\)，只有 \(X^{o(1)}\) 种选择。又 \(qh\mid n_2-n_1\ne0\)，故 \(n_2\) 至多 \(O(V/(Ph))\) 种，真计数相对为 \(O(X^{o(1)}/G)\)。原始零频先对每个 \(q,h\) 数相容对 \(\ll V^2/(Ph^2)\)，同界成立。

其余 \(h\le G\)，因为两短变量平方自由，匹配稿 (7) 的相位修正完全适用，且 \(g=1\)。写 \(n_i=h p_i,\ p_1-p_2=q j_0,\ j_0\ne0\)。固定 \(j_0\)，由匹配稿 (8)，\(q\) 上的正交核绝对积分至多 \(\tau(X)\log(2P)\)，这一步依赖 Cauchy 已去掉 \(\gamma_q\)。频率主尺度 \(F_0=P/M\)，差式长度 \(J_0=V/P\)，两长变量尺度为 \(V/h,V\)，Bettin–Chandee 的整参数为 \(\pm X j_0\)。代入匹配稿第 5 节的末式，连同至多 \(G^8\) 的余类及公因子损失，相对界为
\[
 X^{o(1)}G^8
 \left((V/P)^{3/20} X^{-17/20} V^{33/20}
       +X^{-1}V^{15/8}\right).
\]
在 \(\log P/\log X\ge1/2-o(1)\) 时，括号内第一项幂指数至多
\[
 \frac95 v-\frac{37}{40}+o(1)
 \le -\frac95\epsilon+o(1).
\]
第二项幂指数至多 \(15\cdot37/(8\cdot72)-1<- .036\)。所以有固定幂节省。若某 \(h\) 使差式长度不足 1，仍按实际非零 \(j_0\) 求和，其数至多 \(O(V/(Ph))\)。由此完成 (3)，开方后用足够大的 \(A'\) 支付所有二进段及外层对数幂，证得 (2)。

## 4　原始有符号混合项的大素因子

恢复 [整数盒稿](C-complete-pan-hb.zh.md) 的 \(N,L=\log N,I,\eta,Q,K,F_J\)。给定固定
\[
 1/2<\theta<37/72-\epsilon,\qquad
 J_d\subset(Q,N^\theta],\qquad J\subset[1,N],
\]
这里 \(\theta\) 替换原稿的 .505。给定任意 \(A>0\)，取足够大的固定 \(B_6\)，定义
\[
 \mathcal P_+=\{p\ {\rm prime}:\ N^\theta L^{B_6}\le p\le N^{37/72-\epsilon}\}.
\]
则
\[
 \boxed{\displaystyle
 \sum_{\substack{x+y=N,\ x,y\in I\\
               \exists p\in\mathcal P_+,\ p\mid y}} K(x)F_J(y)
 \ll_{A,\epsilon,\eta} N L^{-A}.}\tag{7}
\]
这里 \(F_J\) 是整个硬区间除数和，不限于两三个素因子的 \(y\)。若将大素数段下端替换为 \(N^{\theta+\delta}\) 且固定 \(\delta>0\)，不需随 \(A\) 改变区间。

证明如下。这样的 \(p>\sqrt N\) 唯一，\(y=pm,\ m<p\)，故按卷积展开有
\[
 F_J(pm)=\sum_{\substack{s\mid m\\s\in J}}\lambda(s)
 +\sum_{\substack{s\mid m\\ps\in J}}
 \left(-\lambda(s)+\sum_{b\mid s}\mu(s/b)\psi(pb)\right).
\]
把 \(p\) 在各二进段上按公比 \(1+L^{-B_7}\) 切格。每个非空素数格内固定一枚代表素数，随之固定 \(F_J(pm)1_{pm\in I}\) 对 \(m\) 的系数。对固定 \(s\mid m,b\mid s\)，条件 \(ps\in J,\ pm\in I,\ N^{.1}\le pb\le N\)，以及 \(\psi(pb)\) 中各素因子与 \((pb)^\eta\) 的比较只有常数个跳变格。\(p\) 与各 \(b\) 互素且大于所有 \(b\) 的素因子。每个 \(m\asymp N/V\) 的坏格至多 \(O(\tau(m)^2)\)，每格整数点 \(O(V L^{-B_7})\)，故坏 \(y\) 的总数至多 \(N L^{-B_7+O(1)}\)。非跳格用对数坐标的连续性，误差 \(\ll_\eta\tau(m)^2 L^{-B_7}\)。在真计数上以固定阶除数矩和 Cauchy 累计即可。固定后还可仅保留 \(m\) 使该素数格全部落在 \(pm\in I\) 内，边界误差归于同一坏集。

按整数盒稿第 3 节，先去掉 \(a=(d,N)>A_0=\exp((\log L)^3)\) 的点，再因 \(a<p,\ a\mid pm\) 得 \(a\mid m\)。写 \(m=a m',\ X=N/a,\ k=d/a\)。对单个 \(y\) 所减主项由该稿 (2) 后的 \((k,Ny)=1\) 模数和给出任意对数节省，故只须估计中心化的 \(m'p\equiv X\bmod k\)。将 \(m'\) 分到左端尺度 \(M\) 的 \([M,1.01M]\) 盒，\(p\) 的尺度 \(V\) 取该格最小素数，则
\[
 MV\asymp X,\qquad \sqrt X\le V\le X^{37/72-\epsilon/2},
 \qquad k\le N^\theta/a\le V/(\log X)^B
\]
只须 \(B_6\) 足够大。固定后的 \(m'\) 系数由常数倍的 \(\tau(a)^2\tau(m')^2\) 控制，\(|\lambda(ak)|\le\tau(a)\tau(k)\)。用 (2) 取第二列为该格内素数指示并把外部常数提出，最后按
\(\sum_{a\mid N}\tau(a)^3/a\ll L^{O(1)}\) 累计。先选 \(B_7\) 控制原误差，再取 (2) 的节省支付格数及调和损失，最后定 \(B_6\)，得到 (7)。

对 \(J=[1,N]\) 有 \(F_J=\psi\)。只看真二因子时，若大素因子指数固定在 \(1/2<\theta_1<\theta_2<37/72\) 内，其半径权模型的一侧质量为 \(4(\theta_2-\theta_1)\)，因有序坐标密度 \(dt/(t(1-t))\) 与权 \(4t(1-t)\) 相消。这里的区间可以选在 \(\theta<\theta_1\) 时全部落入 (7)。该一侧质量描述所删分解的支撑，不能换成双素数对数的增量。没有证明 (7) 在所有 \(y\) 上成立，也没有估计两个除数都远大于平方根时的剩余相关。
