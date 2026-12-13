# C　两三因子主项的大合数模分解与负部障碍

检验 [第三坐标判据](C-complete-richert-three.zh.md) 的实际主项。思路取自潘承洞 1982 年 *A New Attempt on Goldbach Conjecture* 的双大除数分拆（本机文字层 第 2、4、5 页，先前文献核对）。旧刊 OCR 漏掉若干公式，本文只借用拆分思路，以下等式重新证明。另核对本机 GL-A0038 的定理 1、2 及 GL-W2037 的引言。前者的进程与固定平移结论，后者提及的渐近筛，均未提供本文所需的增长反射端点有符号和。不从这些旧材料推断其他来源中不存在相应定理。

## 1　目标与三种写法

固定 \(0<\eta<1/10\)，应用时取 \(2^{-44}\)。令 \(C_\eta(n)\) 为平方自由的二因子、三因子整数的半径稿权 \(C\)，要求每个素因子至少 \(n^\eta\)，其他位置置零。取
\[
 I=[N/4,3N/4],\quad H=N/2,\quad L=\log N,\quad
 U=H\mathfrak S_N/L^2,\quad s_\eta=\int C_\eta\,d\nu,\quad
 D_N=\frac1U\sum_{x+y=N,\ x,y\in I} C_\eta(x)C_\eta(y).
\]
仍是给定的单个大偶数 \(N\)，不作偶数平均。为对除数也定义同一权，取
\[
 \psi(a)=1_{\{N^{1/10}\le a\le N\}}\frac{\log a}{L} C_\eta(a),
 \quad\lambda=\mu*\psi,\qquad M=\sum_{y\in I}\psi(y).
\]
这里 \(\mu\) 为 Möbius 函数。所有 \(\lambda(d)\) 在 1、素数和素数幂上均为零，\(|\lambda(d)|\le\tau(d)\)。令 \(Q=\sqrt N/L^B\)，\(B\) 为下文乘积 BV 所需的充分大固定常数。定义
\[
 A(n)=\sum_{\substack{d\mid n\\d\le Q}}\lambda(d),\quad
 R(n)=\sum_{\substack{d\mid n\\d> Q}}\lambda(d),\quad
 E(d)=\sum_{\substack{y\in I\\y\equiv N\bmod d}}\psi(y)-M/\varphi(d).
\]
则有
\[
 \boxed{\begin{aligned}
 D_N&=s_\eta^2+\frac1U\sum_{x+y=N,\ x,y\in I}R(x)R(y)+o(1)\\
 &=s_\eta^2+\frac1U\sum_{\substack{Q<d\le3N/4\\(d,N)=1}}\lambda(d) E(d)+o(1).
 \end{aligned}}\tag{1}
\]
注意 \(\lambda(d)\) 的除数卷积定义必须含 \(\log a/L\) 这个尺度。仅因 \(a\asymp N\) 时它趋近 1 而在所有除数上去掉它，会改变小模数主项。

对 \(\eta=2^{-44}\)，[两三因子稿](C-two-three-only.zh.md) 的小端积分说明 \(0\le s-s_\eta\le(4+8\log2)\eta\)，\(s=2+4\log2-\pi^2/6\)。因而若对每个充分大偶数都能证明
\[
 \sum_{\substack{Q<d\le3N/4\\(d,N)=1}} \lambda(d)E(d)\ \ge -.005\,U,\tag{2}
\]
则任何共同子列极限上 \(\mathcal J(C,C)\ge\lim D_N\ge s_\eta^2-.005>.9994s^2\)，可由第三坐标判据得到真素数表示。固定截断的边界零质量由分离盒及边际上界保障。**(2) 尚未证明**。第 5 节证明，若逐项只付负部或绝对值，所需估计甚至不成立。首式表达与潘文不同，保留的双大除数项仅出现含至少两个不同素因子的模数。

## 2　小模数主项

先写 \(T_0=N^{1/10}\)。[条件行稿第 2、3 节](C-conditioned-rows.zh.md) 的分段乘积及 PNT 论证直接适用于 \(\psi\)，固定 \(\eta\) 时
\[
 \sum_{a\le Z}\frac{\psi(a)}a
 =\frac{s_\eta}L\log_+(Z/T_0)+O_{D,\eta}(L^{-D})\quad(1\le Z\le N),
 \qquad M=(s_\eta+o(1))H/L. \tag{3}
\]
具体地，在 \([T_0,N]\) 上分二进段，每一素因子至少 \(N^{\eta/10}\)，以公比 \(1+L^{-K}\) 的素数盒夹逼，边界薄带和权误差按任意固定对数幂压下。坐标变换给 \(da\,d\nu/\log a\)，恰好抵消 \(\log a\)。相同乘积 BV 给
\(\sum_{d\le Q}\max_{(b,d)=1}|\sum_{y\in I,\ y\equiv b\bmod d}\psi(y)-M/\varphi(d)|\tau(d)\ll N/L^D\)，先定 \(D\) 再选 \(B\)。

令
\[
 W(Z)=\sum_{am\le Z}\frac{\psi(a)\mu(m)}{am}.
\]
由 (3) 及经典 PNT 的 Möbius 形式，
\[
 W(Z)=\frac{s_\eta}L\sum_{m\le Z/T_0}\frac{\mu(m)}m
        \log\frac{Z}{mT_0}+O_{D,\eta}(L^{1-D}).
\]
对 \(Z\le N\) 有 \(W(Z)\ll1/L\)，对 \(N^{1/5}\le Z\le N\) 有 \(W(Z)=(s_\eta+o(1))/L\) 一致。这里用 \(\sum_{m\le z}\mu(m)/m=O_A(\log^{-A}(2z))\) 及 \(\sum_{m\ge1}\mu(m)\log m/m=-1\)，后者由 \(1/\zeta(1+s)\) 在 \(s=0\) 的导数及前述收敛估计得出。

单模数和满足
\[
 \sum_{\substack{d\le Z\\(d,N)=1}}\frac{\lambda(d)}{\varphi(d)}
 = (s_\eta+o(1))\frac{\mathfrak S_N}{L}
 \quad (Q\le Z\le N).\tag{4}
\]
确实在 \(d=am\) 中可用 \(a\varphi(m)\) 替代 \(\varphi(am)\)，相对误差 \(O(N^{-\eta/10})\)，因 \(a\) 只有两枚或三枚大素因子。并可取消 \((a,N)=1\) 的限制，代价 \(O(N^{-\eta/10}L^{O(1)})\)，因排除的 \(a\) 含一枚整除 \(N\) 的大因子。余下 \(m\) 的系数为 \(\mu(m)1_{(m,N)=1}/\varphi(m)\)，将其写为 \((\mu/{\rm id})*h_N\)，其中 \(h_N\) 的局部生成函数为
\[
 \sum_{i\ge0}h_N(p^i)X^i
 =\frac{1-1_{p\nmid N}X/(p-1)}{1-X/p}.
\]
故 \(\sum h_N=\mathfrak S_N,\ \sum |h_N|\ll\mathfrak S_N\)，且
\(\sum |h_N(k)|\log k\ll\mathfrak S_N(1+\log L)\)。这由展开系数及
\(\sum_{p\mid N}\log p/p=O(1+\log L)\) 得到，后者把素数在 \(L\) 处分开即可。因此 \(\sum_k h_N(k)W(Z/k)\) 中 \(k>N^{1/5}\) 的成本是 \(o(\mathfrak S_N/L)\)，其余用 \(W\) 的一致主项。这证明 (4)。

## 3　两个小除数的 CRT

写 \([A,B]=\sum_{x+y=N,\ x,y\in I}A(x)B(y)\)。由 BV 和 (4)，
\[
 [A,\psi]=(s_\eta^2+o(1))U.
\]
若 \((d,N)>1\) 且 \(d\mid x,\ \psi(y)\ne0\)，则 \(y\) 含一枚整除 \(N\) 的大素因子，按 \(N^{o(1)}\) 除数权付费后仍可忽略。类似地，\([\psi,\psi]/U=D_N+o(1)\)，因两粗乘积的加权总数 \(O_\eta(U)\) 由条件行上筛给出。再用 CRT，
\[
 [A,A]=H\sum_{d,e\le Q}\frac{\lambda(d)\lambda(e)}{de}
   (d,e)1_{(d,e)\mid N}+O(Q^2 L^2).
\]
令 \(d=am,e=bn\) 展开卷积。可把 \((am,bn)1_{(am,bn)\mid N}\) 换为 \((m,n)1_{(m,n)\mid N}\)，对除以 \(H\) 后的和误差为 \(N^{-\eta/10+o(1)}\)。为见这一点，写 \(p\ge N^{\eta/10}\)。只有 \(p\mid a,p\mid bn\) 或对称情形需管。原核非零则 \(p\mid N\)，用
\[
 \sum_{d,e\le Q,\ p\mid d}\frac{(d,e)1_{(d,e)\mid N}}{de}
 \le (1+\log Q)^2\sum_{g\mid N}\frac{\varphi(g)}{g^2}\frac{(p,g)}p
 \ll N^{o(1)}/p
\]
并计除数重数即可。换后核由 \(g\mid(m,n),g\mid N\) 展开上界。若 \(p\mid N\) 则只用 \(p\mid a\) 的 \(1/p\) 节省。若 \(p\nmid N\)，还可用 \(p\mid b\) 或 \(p\mid n\) 再省 \(1/p\)，从而对所有大 \(p\) 求和仍足够。

换后核中 \(m,n\) 的带权生成函数局部因子为
\[
 1-X/p-Y/p+1_{p\mid N}XY/p.
\]
除去两个 \((1-X/p)(1-Y/p)\) 因子，余下
\[
 1+\frac{(1_{p\mid N}/p-1/p^2)XY}{(1-X/p)(1-Y/p)} .
\]
记其二元系数为 \(h_N^{(2)}(j,k)\)。同单变量，有总和 \(\mathfrak S_N\)、绝对和 \(O(\mathfrak S_N)\) 及绝对对数矩 \(O(\mathfrak S_N(1+\log L))\)。故主和为
\(\sum_{j,k}h_N^{(2)}(j,k)W(Q/j)W(Q/k)=(s_\eta^2+o(1))\mathfrak S_N/L^2\)。
因此 \([A,A]=(s_\eta^2+o(1))U\)。

## 4　有符号余项

由 \(\psi=A+R\) 和 \([A,R]=o(U)\)，得到 (1) 首式及 \([R,R]=[R,\psi]+o(U)\)。将后者按大模数展开，非互素情形如上估计。再用 (4) 在 \(3N/4\) 与 \(Q\) 两个端点相减，所减去的公共主项只有 \(o(U)\)。即得 (1) 次式。

## 5　同一真实序列上的绝对值排除

取 \(N=2^k\to\infty\)。对任意固定 \(K>4\)，仅保留 \(N/K\le d\le3N/4\) 的 \(\eta\) 粗平方自由半素数。这些 \(d\) 与 \(N\) 互素，且每一枚都有 \(\lambda(d)=\psi(d)>0\)，因真因子上 \(\psi\) 为零。若存在 \(y\equiv N\bmod d\) 且 \(y\in I,\ \psi(y)>0\)，则 \(y=N-jd,\ 1\le j\le K\)。这种例外 \(d\) 仅 \(O_{K,\eta}(N/L^2)\) 枚。确实对每个固定 \(j\)，以粗半素数 \(d\) 为基础，筛 \(N-jd\) 到 \(N^{\eta/2}\)。对奇素数 \(p\nmid j\)，需去掉的是单位类 \(N/j\bmod p\)，密度 \(1/(p-1)\)，可由条件行稿的最大余类乘积 BV 及线性筛给出 \(O_{j,\eta}(1/L)\) 比例上界。跳过 \(2j\) 的有限个素因子只付固定常数。基础集合本身有 \(O_K(N/L)\) 枚，故例外数成立。

其余 \(d\) 的 \(E(d)\) 全等于 \(-M/\varphi(d)\)。记 \(x_+=\max(0,x)\)，由 (3) 的单独二阶版本及 \(\varphi(d)=d(1+o(1))\) 一致，例外对 \(\sum\psi(d)/\varphi(d)\) 只影响 \(O_{K,\eta}(L^{-2})\)，所以
\[
 \liminf_{N=2^k\to\infty}\frac1U
 \sum_{\substack{Q<d\le3N/4\\(d,N)=1}}(-\lambda(d)E(d))_+
 \ge\frac{s_\eta(2-4\eta)}{\mathfrak S_2}\log(3K/4).
\]
最后让固定 \(K\) 任意增大，左侧为 \(+\infty\)。于是**逐模丢弃正项、只估负部也不可能支付 (2)**。这比单纯指出 BV 的水平不足更强，使用的是真实合数集合和真实偶数序列。它不排除在合并模数后用有符号消去。尤其 \(d=x\) 为粗半素数时 \(\lambda(d)=\psi(d)\)，其中仍有原先困难的主项，这个分解本身没有把它算出。
