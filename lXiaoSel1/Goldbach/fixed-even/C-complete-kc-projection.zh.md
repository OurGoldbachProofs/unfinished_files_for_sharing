# C　保留带外全部因子的分布转移

本页依赖 [逐列稿 (1)](C-complete-kc-columns.zh.md) 及项目 Dirichlet GRH。以下转移直接从指定偶数的真素数 \(x\) 出发，保留 \(m=N-x\) 在指定素数带以外的**整个整数部分**，以及每一带内含重数的素因子枚数。在标记足够的部分得到允许稀薄筛选的单侧上界，进而在整个中段得到总变差收敛。此处尚不能决定 \(m\) 为素数的概率。

## 1　适用的投影

令 \(N\) 为充分大偶数，\(L=\log N\)，\(I=[N/4,3N/4]\cap\mathbb Z\)，\(H=|I|\)，
\[
 dP_N(m)=L\,1_{\mathbb P}(N-m)1_{(m,N)=1},\qquad
 dQ_N(m)=1_{(m,N)=1}\mathfrak S_{Nm}
 \quad (m\in I).
\]
两者均为对计数测度的密度。\(\mathfrak S_n=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,p\mid n}(p-1)/(p-2)\) 对偶数 \(n\) 定义。互素条件只从真素数中删去 \(N\) 的素因子。

固定 \(0<\alpha<\beta<1/2\)，\(\mathcal B_i\) 为满足 \(p\nmid N\) 和
\[
               2^i L^\alpha<\log p\le2^{i+1}L^\alpha
\]
的素数。只取 \(i\ge0,\ 2^{i+1}L^\alpha\le L^\beta\) 的完整带，置 \(\mathcal B=\bigcup_i\mathcal B_i\)。对正整数 \(m\) 定义
\[
  m_{\rm out}=m\big/\prod_{p\in\mathcal B}p^{v_p(m)},\qquad
  n_i(m)=\sum_{p\in\mathcal B_i}v_p(m),\qquad
  \pi(m)=(m_{\rm out},(n_i(m))_i).
\]
在本页 \(k\) 为达到逐列稿要求的任一固定整数。令 \(\mathcal G\) 为所有选取 \(k\) 个带、任意两个索引相差至少 3 的集合。令
\[
 R(\pi(m))=\sum_{G\in\mathcal G}\prod_{i\in G}n_i(m),\qquad
 \mathcal R=\{m\in I:R(\pi(m))>0\}.
\]

对每个固定 \(\epsilon>0\)，以下对投影上的所有 \(0\le f\le1\) 一致成立，
\[
 \boxed{\displaystyle
 \sum_{\mathcal R} f(\pi(m))dP_N(m)
 \le(1+\epsilon)\sum_{\mathcal R} f(\pi(m))dQ_N(m)
                  + O_\epsilon(NL^{-6}).}                       \tag{1}
\]
进而有全区间的总变差结论
\[
 \boxed{\displaystyle
 \sup_{|f|\le1}
 \frac1H\left|\sum_{m\in I}f(\pi(m))(dP_N(m)-dQ_N(m))\right|=o(1).} \tag{2}
\]
允许每个 \(N\) 单独选择任意有界复权，包括基于因子表的任意事件。特别地，\(\Omega(m)\)、全部大于 \(\exp(L^\beta)\) 的素因子的精确整数值、低于 \(\exp(L^\alpha)\) 的素因子的全部重数，都可以一起保留。带内素因子的具体数值未保留。若额外保留平方自由指标或 Möbius 函数，(2) 仍成立，因带内出现平方的部分总质量可忽略。

## 2　按分解数归一

对每个 \(G\in\mathcal G\)，用一带一枚素数的乘积 \(b\)，置 \(m=bz\)。各带起点比至少 8，因而 \(G\) 满足逐列稿的分离要求。重要的是不论带内选中哪一枚素数，均有
\[
             \pi(bz)=(z_{\rm out},(n_i(z)+1_{i\in G})_i)
                    =:\pi_G(z).
\]
故末列可以选
\[
                  C_G(z)= f(\pi_G(z))/R(\pi_G(z)).
\]
分母至少 1，列权不依赖所取的 \(b\)。对每组调用逐列稿 (1)，乘 \(L\) 后求和。左边为各个 \(m\) 的实际标记分解数除以 \(R(\pi(m))\) 后的 \(f\,dP_N\) 和。每种分解都要求 \(b\) 平方自由，故比值至多 1。若 \(m\in\mathcal R\) 且带内不含平方，则比值恰为 1。带内平方的全部整数个数至多
\[
          N\sum_{p>e^{L^\alpha}}p^{-2}\ll N e^{-L^\alpha}.
\]
即使每项付 \(L\) 也小于任意固定对数幂误差。右边用 \(\mathfrak S_{Nz}\le\mathfrak S_{Nbz}\)，同样逐 \(m\) 合并，总分解权至多 1。因组数 \(O_k((\log L)^k)\)，总误差 \(O_\epsilon(NL^{-7}(\log L)^k)=O_\epsilon(NL^{-6})\)，证得 (1)。

## 3　缺少标记的质量

对任意带的子并 \(\mathcal C\subseteq\mathcal B\)，记
\[
 P_0(\mathcal C)=\prod_{p\in\mathcal C}
                 \left(1-\frac1{p-1}\right),\qquad
 U(\mathcal C)=\{m\in I:p\nmid m\text{ 对所有 }p\in\mathcal C\}.
\]
对每个固定 \(B>0\)，有
\[
 \begin{aligned}
 H^{-1}P_N(U(\mathcal C))&=P_0(\mathcal C)(1+O(1/L))+O_B(L^{-B}),\\
 H^{-1}Q_N(U(\mathcal C))&=P_0(\mathcal C)+O_B(L^{-B}).           \tag{3}
 \end{aligned}
\]
第一式若把 \(L\) 换成真实权 \(\log(N-m)\)，相对 \(O(1/L)\) 可去掉。

这里给出模型整除计数的细节，后面也可用于其他素因子。对任意固定 \(0<\xi<1,\ d\le N^{1-\xi},\ (d,N)=1\)，一致有
\[
       \sum_{m\in I,\ d\mid m}dQ_N(m)
         =\frac H{\varphi(d)}\left(1+O_{\xi,B}(L^{-B})\right).    \tag{4}
\]
事实上置 \(m=du\)，对 \((u,N)=1\) 展开
\[
 \mathfrak S_{Ndu}=\mathfrak S_{Nd}
  \sum_{\substack{r\mid u,\ (r,Nd)=1\\r\ {\rm sf}}}
                         \prod_{p\mid r}(p-2)^{-1}.
\]
取 \(U=N/d\)。\(r\le\sqrt U\) 的倍数列按 \((u,N)=1\) 反演，得到 \(\varphi(N)H/(Ndr)+O(\tau(N))\)。这些误差求和仅 \(N^{o(1)}\)，因为 \(r\) 的系数和为固定对数幂。\(r>\sqrt U\) 按 \(U/r\) 付费，绝对尾由 \(\prod_{p>2}(1+\frac1{\sqrt p(p-2)})<\infty\) 控制为 \(O(U^{3/4})\)。乘上 \(\mathfrak S_{Nd}\ll\log L\) 后误差可吸收。主积为
\[
 \frac Hd\,\frac{\varphi(N)}N\,\mathfrak S_{Nd}
          \prod_{p\nmid Nd}\left(1+\frac1{p(p-2)}\right)
                 =\frac H{\varphi(d)}.
\]
等式不要求 \(d\) 平方自由。

在 (3) 的两边对 \(p\in\mathcal C\) 用相邻奇偶阶 Bonferroni 截断，阶数取 \(C_B\log L\) 左右，\(C_B\) 足够大。整除模数及其总个数均为 \(\exp(O_B(L^\beta\log L))=N^{o(1)}\)。在真素数上用 [逐列稿所用项目 GRH 前缀估计](C-complete-kc-shifted.zh.md) 与特征正交，真对数权逐模误差 \(O(\sqrt N L^2)\)，(4) 的模型误差亦可由上述幂次估计直接累加。主项的阶乘尾因 \(\sum_{p\in\mathcal C}1/(p-1)=O(\log L)\) 而达到所需精度。这证明了 (3)。

Mertens 定理给 \(P_0(\mathcal B)\asymp L^{-(\beta-\alpha)}\)，去掉任意固定数目的整带至多多付一个常数。若 \(R=0\)，贪心地选取最小非空带并排除其后两个带，至多进行 \(k-1\) 次，便覆盖全部非空带。故存在 \(O_k((\log L)^{k-1})\) 种覆盖选择，每种只删去至多 \(3(k-1)\) 个带。对其余带用 (3) 得
\[
        P_N(I\setminus\mathcal R)+Q_N(I\setminus\mathcal R)
          \ll_k H\,L^{-(\beta-\alpha)}(\log L)^{k-1}.           \tag{5}
\]
取 \(\mathcal C=\varnothing\) 还得到两种总质量均为 \((1+o(1))H\)。投影后取 \(f\) 为正偏差点的指标，用 (1)、(5) 并令 \(\epsilon\downarrow0\)，得正偏差和 \(o(H)\)。总质量给出负偏差和同阶，从而 (2) 成立。

## 4　大素因子的完整极限与符号

以下记 \(m=N-x\)，在 \(x\in I\) 的真素数上均匀抽样。按递减次序列出 \(m\) 的素因子 \(p_1,p_2,\dots\)，包括重数，缺项的对数置零。令 \(\mathbf v(m)=(\log p_i/\log m)_i\)。则沿全部充分大偶数 \(N\) 的极限为
\[
       \mathbf v(m)\ \Longrightarrow\ {\rm PD}(1),\qquad
       \mathbb E[\lambda(m)\Phi(\mathbf v(m))]=o(1),\qquad
       \mathbb E[\mu(m)\Phi(\mathbf v(m))]=o(1).                 \tag{6}
\]
第一式至少在所有有限维分布意义成立，第二、三式对任意固定前几坐标的有界连续函数成立。这里 \(\lambda(m)=(-1)^{\Omega(m)}\)，\(\mu\) 为 Möbius 函数。故含重数的素因子总数奇偶在极限下均匀，并与大素因子分布独立。

定义 \({\rm PD}(1)\) 为独立均匀随机数 \(U_i\in(0,1)\) 所给 \(U_i\prod_{j<i}(1-U_j)\) 的递减重排。下文从 (4) 直接识别此分布。在 \(Q_N/H\) 上，对每个整数 \(r\ge1\) 取以下加权阶乘测度，
\[
 \nu_{N,r}=\frac1H\sum_{m\in I}dQ_N(m)
      \sum_{\substack{q_1,\ldots,q_r\mid m\\q_i\ {\rm 互异素数}}}
      \prod_{i=1}^r\frac{\log q_i}L\ 
       \delta_{(\log q_1/L,\ldots,\log q_r/L)} .
\]
内和有序，\(q_i\mid m\) 逐一要求。对开单纯形 \(t_i>0,\ \sum t_i<1\) 的紧支测试，由 (4) 有 \(\nu_{N,r}\to dt_1\cdots dt_r\)。确实此处 \(q_i>N^c,\ \prod_i q_i\le N^{1-c}\)，\(c>0\) 固定。每个坐标的素数测度为 \(\sum_q(\log q)/(L(q-1))\,\delta_{\log q/L}\)，由 Mertens 定理趋于 \(dt\)。删掉 \(q\mid N\) 和重复素数的成本为 \(o(1)\)。

没有边界逃逸。取 \(r=0\) 的质量为 \(Q_N(I)/H\to1\)。对任意 \(r\ge0\)，因全部互异素因子的对数和不超过 \(L\)，
\[
 \|\nu_{N,r+1}\|\le \int (1-\textstyle\sum_{i=1}^r t_i)d\nu_{N,r}.
\]
若 \(r\) 阶已经在闭单纯形弱收敛，右边趋于 \(1/(r+1)!\)。这正是下一阶开单纯形内部已达到的质量。正性与紧性给出下一阶在闭单纯形的弱收敛，归纳完成。

给每个不同素因子一枚质量 \(t=\log q/L\)。余下质量 \(1-\sum_{q\mid m}\log q/L\) 归入一个终止项，涵盖高素数幂和 \(\log m\) 与 \(L\) 的差。按剩余质量比例不放回抽样。前 \(r\) 次均抽到真实因子的有序测度，在内部由 \(\nu_{N,r}\) 乘
\[
                 \prod_{i=1}^{r}(1-t_1-\cdots-t_{i-1})^{-1}
\]
并除以 \(Q_N(I)/H\) 得到。该极限密度经 \(t_i=U_i(1-t_1-\cdots-t_{i-1})\) 换元恰为总质量 1 的均匀乘积。因此对每个固定 \(r\) 都没有终止或边界质量留下。抽样 \(r\) 次后未抽到的总质量期望趋于 \(2^{-r}\)。把抽到的 \(r\) 个因子排序并补零，和全部含重数序列相比，每个坐标的误差至多未抽到的总质量，再付换用 \(\log m\) 的 \(O(1/L)\)。先固定 \(r\) 再令其趋于无穷即得所需极限。

对于符号，把 \(\lambda(m)\) 或 \(\mu(m)\) 插入上述测度。对 (4) 范围内的平方自由 \(d\)，有
\[
 \sum_{m\in I,\ d\mid m} dQ_N(m)\,\chi(m)
       \ll_{\xi,B}\frac{H}{d}L^{-B},
             \qquad \chi=\lambda\ \text{或}\ \mu .              \tag{7}
\]
为核对，写 \(m=du\)，先提取 \(\chi(d)\mathfrak S_{Nd}\)，余下为 \(\chi*g\) 在相应 \(u\) 区间的和。对 \(\lambda\)，\(g\) 为平方自由支撑的乘性函数，\(p\mid N\) 时 \(g(p)=1\)，\(p\mid d\) 时 \(g(p)=0\)，其余为 \(-1/(p-2)\)。对 \(\mu\)，\(g(p^j)=1\) 当 \(p\mid Nd\)，否则 \(g(p^j)=-1/(p-2)\)，均取 \(j\ge1\)。逐素数卷积即可验证。两者都有
\[
 \sum_a |g(a)|/a\ll\log L,\qquad
 \sum_a |g(a)|/\sqrt a\ll\exp(O(\sqrt L)).
\]
在 \(U=N/d\) 尺度，\(a>\sqrt U\) 的卷积尾为 \(O(U^{3/4}\exp(O(\sqrt L)))\)。其他项使用 [He–Huang 第 201 页 (1.2) 中的 Davenport 估计](https://www.impan.pl/shop/en/publication/transaction/download/product/91740?download.pdf=#page=1) 取零相位，得到 Möbius 和的任意对数幂节省。对 Liouville 用 \(\lambda(n)=\sum_{a^2\mid n}\mu(n/a^2)\)，在 \(a=n_{\max}^{1/4}\) 附近截开即可。吸收 \(\mathfrak S_{Nd}\ll\log L\)，得到 (7)。

于是带符号阶乘测度在内部弱趋零，其绝对值受未带符号的正测度支配。上面不放回抽样的每一步都仍可在紧内域先取极限，再由正测度控制边界与尾项，因此两条带符号极限成立。

这些证明目前是在 \(Q_N/H\) 上完成。将 \(m\) 的带内因子全部删去，不改变其余素因子的对数除以 \(L\)。对递减排列的任何前几坐标，被删去的因子至多为 \(L^{\beta-1}\)，故各坐标变化至多 \(L^{\beta-1}\)。同时 \(\lambda\) 和带外平方自由性均从 \(\pi\) 可知，带内出现平方的成本如第 2 节。由 (2) 及一致连续性，得到 \(P_N/H\) 上的 (6)。最后由真素数定理还原到所述均匀抽样。

## 5　可直接读出的数值比例

对于 \(1/2\le t<1\)，每个 \(m\le N\) 最多有一枚素因子 \(>N^t\)。由第一阶极限在 \([t,1]\) 上除以该坐标，得到
\[
         \Pr(P^+(N-x)>N^t)\longrightarrow\log(1/t).
\]
特别地，超过平方根的极限比例为 \(\log 2\)。一般固定 \(u\ge1\)，\(\Pr(P^+(N-x)\le N^{1/u})\to\rho_{\rm Dickman}(u)\)。事实上第一个均匀抽样块必须 \(\le1/u\)，其余块缩放后独立同分布，故该极限 \(F\) 在 \(0<u\le1\) 为 1，\(u>1\) 满足 \(u F(u)=\int_{u-1}^u F(v)dv\)，即 Dickman 方程。各固定正阈值处无原子，因为每个被排列的原始块均有连续分布。上述比例中再要求 \(\Omega(N-x)\) 为奇数或偶数，均为原极限的一半。

本页给出的是反射 \(N-x\) 的分布结论。即使令 \(t\) 固定且任意接近 1，仍未识别 \(N-x\) 恰为素数的稀薄事件。
