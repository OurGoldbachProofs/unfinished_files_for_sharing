# R97r-G · 完整小标身份表上的 M6 截断；同一整数的两大标不能各自独立抽样

固定 \(h=2\) 或 \(-2\) 单独成立，沿 [R97r-E](pressure.md) 的真样本和 \(H\) 归一，\(x>c=.01\)，大标 \(I=(a,b]=(.182,.206]\)。以下是 [audit41/applied](audit41/applied.md) 的加强，不把小标身份先遗忘。**模型错差是有上限的 limsup，不是零、不是有效起算点**。本页未将任何主项重新扣到 [R97r-F](refund.md)。

## 1. 精确的表

取 \(\alpha\in\{1.1,2\}, J=(c,z], z=c\alpha\)，素数位置 \(v_p=\log_X p\)。令 \(\mathcal J\) 为 J 内全体素，\(S(n)=\mathcal J\cap\{r:r\mid n\}\)，\(j=|S(n)|\)，\(A_X=\sum_{r\in\mathcal J}1/(r-1)\to A=\log\alpha\)。大标组 P 有 \(u=1,2\) 个不同 I 素且不记次序，\(d_P=\prod_{p\in P}p\)，\(D_p=4\log_n p(1-\log_n p)\)，\(D(v)=4v(1-v)\)。对 \(u=2\) 只用 \(\alpha=1.1\)。定义两张**非概率**表
\[
 \mu(P,S)=\Big[1_{x>c}1_{d_P\mid n}1_{S(n)=S}\prod_{p\in P}D_p\Big],
\quad
 \pi(P,S)=\frac{e^{-\gamma}}{c}\prod_{p\in P}\frac{D(v_p)}{p-1}
               \prod_{r\in S}\frac1{r-1}
               \prod_{r\in \mathcal J\setminus S}\left(1-\frac1{r-1}\right).
\]
特别地，每个 n 都按其真实 u 子集数投票，不是宣称只恰有 u 个 I 素。取 \(w_i=(1+i/A_X)^s\)，表中 TV 表示 **无 1/2** 的 \(\limsup_X\sum_{P,S} w_{|S|}|\mu-\pi|\)：

| \(\alpha\) |u|截断 m|s=1 上限|s=2 上限|
|---:|---:|---:|---:|---:|
|1.1|1|24|\(1.37\cdot10^{-25}\)|\(5.04\cdot10^{-24}\)|
|2|1|13|\(9.66\cdot10^{-7}\)|\(1.051\cdot10^{-5}\)|
|1.1|2|6|\(9.71\cdot10^{-5}\)|.00198|

因此可在每个 P 上按**所有小标素的确切身份**和 X 任意挑 \(|f(P,S)|\le w_{|S|}\)，并同时收费。不能依同一 \((P,S)\) 内尚未查询的 \(n\) 或其他素因子选择。尤其不能直接插入一般的 \(F(n)\) 或 \(\lambda(n)\)。

## 2. 所有子集一起收费的证明

记 \(\mu^\uparrow(P,B)=\sum_{S\supseteq B}\mu(P,S)\)，\(\pi^\uparrow\) 类同。令
\[
 G=4\int_a^b(1-v)\,dv=.077376,\quad W_u=\frac{G^u}{u!c},\qquad
 s_i=\left\lfloor\frac{\theta_u-iz}{c}\right\rfloor,\qquad
 \theta_1=.293,\quad\theta_2=.093.
\]
对 \(0\le i\le m\) 令 \(\mathcal E_i=\sum_{P,\ |B|=i}|\mu^\uparrow-\pi^\uparrow|\)，则
\[
 \limsup \mathcal E_i\le W_u\frac{2}{s_i!}\frac{A^i}{i!},\qquad
 \lim\sum_{P,\ |B|=i}\pi^\uparrow(P,B)=W_u e^{-\gamma}\frac{A^i}{i!}.       \tag{1}
\]
上表三档末阶 \(s_m=2,3,2\)。与 [audit41/applied §1](audit41/applied.md) 相同，但这里对每个 P、B 先取绝对值。筛某行的剩余商，e 的素因子 ≤\(X^c\)，模为 \(d_P e\prod_{r\in B} r\)。单大标用普通 BV，总模 ≤\(X^{.206+.293}=X^{.499}\)；双大标用 [R97r-F §3](refund.md) 的 Maynard I v2 Thm 1.1，\(q_2=d_P\le X^{.412},q_1=e\prod_{r\in B}r\le X^{.093-\varepsilon'}\)。三约束左端在未减裕量时为 .917、4、9.688；第二项恰等，因此**先减**固定小裕量，在 X 极限后再令其归零。大素、小标和 e 三类完全分离，每模唯一恢复，无额外幂损。每个 \((P,B)\) 都可用上下筛夹住，偏离中心至多 \(2\rho(s_i-1)/s_i\le2/s_i!\) 的模型单位加本行绝对余项，取绝对值后总价同界。若 \(s_i=2\)，取连续极限，低端可直接用零。用无权上筛及大标个数有界，可先还原 \(\log_n p\)；\(\pi^\uparrow\) 中未指定标签求和恰为一。Mertens 及碰撞尾给 (1)。

以下有限式不假定独立。令 \(B_i=\sum_{k=0}^i\binom ik w_k\)，\(\Pi_m=\sum_{P,\ |B|=m}\pi^\uparrow(P,B)\)。则对 \(m\ge s\) 有
\[
 \sum_{P,S}w_{|S|}|\mu-\pi|
 \ \le\ \sum_{i=0}^m B_i\mathcal E_i+(B_m+w_m)\Pi_m.                \tag{2}
\]
证明：固定 P、目标小标集合 S、\(|S|=k<m\)。对 \(B\supseteq S\) 的偏序和交替到 \(|B|=m-1,m\)，恰为相邻的上下包。其符号机制就是 [M6 inner_sign](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/QuotientLabelOverlapTruncations.lean#L167)，这里直接在**身份集合格**上重证：对单个 \(T\supseteq S\) 贡献 \(\sum_{j\le l}(-1)^j\binom{|T|-|S|}j\)，若 \(T\ne S\) 则值为 \((-1)^l\binom{|T|-|S|-1}l\)；否则为 1。这个集合版不计小标重数，不拿积整除的 M6 直接等同于 lcm。对两张表使用相反端点，比较其共同截断时收费 \(\sum_{B\supseteq S,|B|\le m}|\mu^\uparrow-\pi^\uparrow|\)，再付模型末项 \(\sum_{B\supseteq S,|B|=m}\pi^\uparrow\)。乘 \(w_k\) 后每个阶 i 的项最多被收费 \(B_i\)，末阶因 k<m 只有 \(B_m-w_m\)。当 \(|S|=j\ge m\)，由 \((1+j/A_X)^s\le w_m(j/m)^s\le w_m\binom jm\)，两表的尾合价至多 \(w_m(\mathcal E_m+2\Pi_m)\)，即得 (2)。这一步是使**逐标全 TV**不随标签数爆掉的关键。

## 3. 直接回到真实的居中因子：不能误配两份独立噪声

取 \(\alpha=1.1\)，
\(Z_I=(1-j/A_X)\sum_{p\mid n,\ v_p\in I} D_p\)，它是 [R97e](../lead/pure.md) 的 I 部分 \(M_1^I/(-2)\)。令 \(R=\sum D_p\)，\(R_d=\sum D_p^2\)（同一求和域）。有
\[
 \begin{array}{l|c}
 \text{真量}&\text{下上极限的外包}\\\hline
 [1_{x>c}(1-j/A_X)^2R_d] &(28.493615565063,\ 28.493615565066)\\
 [1_{x>c}(1-j/A_X)^2(R^2-R_d)] &(3.526395040990,\ 3.527381191102)\\
 [1_{x>c}Z_I^2] &(32.02001060605,\ 32.02099675617)
 \end{array}
\]
这是**全 x 过关**的标记平方，不预删两素。第二行只含 ≥3 素，因为两枚 I 素相乘不够 X，所以它也是原 T₁ 支撑上的真实交叉项。若误以为对每个 p 独立重抽自己的 j，均值零会把整个第二行抹掉。真实的两个中心在同一 n 上共用 j。

数价用 (1) 的前三阶，无需放大至 (2)。令 \(G_2=16\int_a^b v(1-v)^2\,dv\)。两行分别取 \(R_1=G_2,R_2=G^2\)，因平方展开双标系数为 2，抵消 \(2!\)。对角按 \(D_p^2\) 重作 (1)，其余相同。中心价为 \(e^{-\gamma}R_u/(cA)\)，这来自独立**小素之间**的 \(\operatorname{Var}(j)=A_X-\sum_{r\in\mathcal J}1/(r-1)^2=A+o(1)\)。由
\((1-j/A_X)^2=1+(A_X^{-2}-2A_X^{-1})j+2A_X^{-2}\binom j2\)
知相对中心的绝对偏离上极限至多
\[
 \frac{R_u}{c}\left(\frac2{s_0!}+(1/A-2)\frac2{s_1!}+\frac2{s_2!}\right).
\]
见 [labels97.py](labels97.py) 的有理复算与 1,500 个任意非负表对的 (2) 回归测试。此信息能排除独立重抽的伪模型，却不提供同一 n 的 \(F\cdot Z_I\) 有号上界，也不是第二次退扣正部。
