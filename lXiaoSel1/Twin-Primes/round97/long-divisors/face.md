# LD62 · 超半级真实小素幂行的输出残差：一条四素面与一个平衡两素窗

**结论先列。** 固定一个 \(h=\pm2\)，\(X<n\le2X\)，\(m=n+h,\ L=\log X\)，\(H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)。指示 \(P_j(m)\) 表示 m 无重、恰 j 素、最小素因子 \(>X^{.165}\)；此处 \(1\le j\le6\)，\(P_1\) 即原素。记
\[
 T_X(f)=\frac1H\sum_{n\sim X,\ n\ {\rm odd}}1_{P^-(n)>X^c}
 A(n)f(n+h),\qquad A(n)=\sum_{t\mid n,\ t<\sqrt n}\mu(t).
\]
\(c>0\) 充分小且固定，X 极限在先。令 \(M=\lceil\log(1/c)\rceil,\ w=(4M+6.5)c\)，记 \({\cal D}_w\) 为 [LD57](nested.md) 的四素 D 区（宽度参数 \(\Delta=w\)），
\(Q_w=P_2\,1_{\{|\log_X P^-(m)-1/2|\le2w\}}\)。本稿得到
\[
 \begin{split}
 &\limsup_X\sum_{j=1}^6|T_X(P_j)|\ll c^2,\qquad v=(6,-11,6,-1,0,0),\\
 &\limsup_X\sum_{j=1}^6\left|T_X(P_j)-\frac{v_j}{6}T_X(P_1)\right|\ll c^3,\\
 &\limsup_X\big(|T_X(P_1)+6T_X(1_{{\cal D}_w})|
               +|T_X(P_1)+3T_X(Q_w)|\big)\ll c^3.                  \tag{1}
 \end{split}
\]
这是**真有号**量的联合限制，而非逐项的无号估计。尤其 \(T_X(P_1)\)（含原孪生数和奇阶合数余项）在二次误差内，只须从平衡两素**窄窗**取回一个实数。窄窗与 D 区是同一笔的两种替代，不是叠加，未证明这个实数有正负号或二次项非零。更细的版本对任意共同的多对数分格也保留真邻点及有号性。

## 1. 允许表、主系数与行定理

沿 [LD61 (1)](dispersion.md) 的 \(s,t,b,y,d,V_s,\pi(s),I\)。此处只需 \(b\le a\)（a 是充分小的**绝对常数**，比该稿的 \(1/24\) 窄）。重述：
\[
\begin{split}
 &Y=X^c,\quad P^+(s)\le Y,\quad 2\nmid s,\quad b=\log_X s,\quad
 I(k)=1_{P^-(k)>Y},\quad \pi(s)=\frac{1}{\phi(s)}
     \prod_{2<p\le Y}(1-\phi(s)/\phi(sp)),\\
 &P^-(t)>Y,\quad y=\log_Xt\le(1-b)/2+\Lambda c,\qquad
 d=(1-b)/2-y+\tfrac12\max(\{0\}\cup\{\log_Xp:p\le X^{.002},\ p\mid t,\ p\ {\rm prime}\}).
\end{split}
\]
允许 \(s,t=1\) 与重数；\(I\) 保证 s 是 n 的完整小素幂部。定义**线性**差
\[
 {\cal R}_{s,t}(f)=\frac LX\sum_{n\sim X,\ n\ {\rm odd},\ st\mid n} I(n/(st)) f(n+h)
              -\frac{\pi(s)}{\phi(t)}C(f),\qquad C(f)=\frac LX\sum_{m\sim X}f(m).
\]
主系数是有限 X 的普通值，不先把 \(\log_Xm\) 换成 1。输出 f 支于所有 \(P_j\) 的并，读排序后的真素因子指数向量；每个阶在全行共同的至多 \(L^D\) 个坐标切点产生的格上取绝对值至多 1 的任意值（\(D>0\) 固定），允许逐 s,t 不同，也允许常数个固定斜率的线性比较。斜率须与行无关；阈值全表共用多对数多个。多重排序的并列可预定规则；实整数的互异不交子积不会并列。

用 \(i=\lfloor b/c\rfloor,\ w_i=((i+1)/2+\lceil\Lambda\rceil+4M+6)c\)。对四元组 x 定义
\[
 \begin{split}
 \Gamma_4(f)(x)={}&6 f_1(\textstyle\sum x_i)
  -2\sum_{1+3} f_2(x_{\cal P})-\sum_{2+2} f_2(x_{\cal P})
  +\sum_{2+1+1} f_3(x_{\cal P})-f_4(x),\\
 &{\cal T}_i f=f+1_{{\cal D}_{w_i}}\Gamma_4(f).                  \tag{2}
 \end{split}
\]
\(f_j\) 指读 j 元输入，\(x_{\cal P}\) 按**无序集合分拆**将各块内指数相加，块和再排序。若块有不止一素，f 的自变量是合并后的指数，**不是**断言该块乘积为素数。因此格函数须在整个对应指数域给定。四项和的项数分别 1、4、3、6，另减一次实际四素格。在 D 区 \({\cal T}_i f\) 忽略 f 的原四素标签，只用前三阶的标签。

取 \(R\ge1,\ A,B,D>0\) 固定，\(0\le g_s\le L^B\tau(s)^B\) 或 \(0\le g_s\le2.1^{\Omega(s)}\)，\(\Lambda\ge0,\ (1+\Lambda)c\le a/32\)，可再减小 c 的绝对上限。对以下两种测试都有
\[
 \boxed{\displaystyle
 \sum_{s,t}g_s R^{\Omega(t)}e^{d_+/c}|{\cal R}_{s,t}(f^{*})|
 \ll_R c(1+\Lambda)^{R+1}
 \sum_s g_s\pi(s)(b+c(1+\Lambda))^\sigma +O_{A,B,c,R,D}(L^{-A}).}       \tag{3}
\]
* \(\sigma=2,\ f^*=f\)；故对所有输出格可同时取绝对和，用每行和每格的最优符号。
* \(\sigma=3,\ f^*={\cal T}_i f\)。也可不用 \({\cal T}_i\)，改要求 \(\Gamma_4(f)=0\) 在每个 \({\cal D}_{w_i}\) 点上成立。若 \(|\Gamma_4(f)|\le K\Delta\) 在 \({\cal D}_{\Delta}\) 对所有档 \(\Delta\le w_i\) 成立，右侧常数可依 K，仍有三次。

阈值 \(w_i\) 的种数在固定 c 时有限；若再切 \({\cal D}_{w_i}\)，原 f 的类别仍为固定数目的边条件及多对数共用格。首常数不依赖格数及 c。它乘的是 s 的基准质量，不能外推到任取稀薄 t 集相对费率。

## 2. 例外上的精确换基与前一宽度的分布

这里列明调用的纸面输入。[S §§2–3](../repository/shapes.md)、[U §2](../repository/nested-tags.md)（均为 R97r）基于 LD56 的三条粗整数轴和 LD57 的墙外真轴。下文再用 [Maynard I v2 Prop.8.1](https://arxiv.org/pdf/2006.06572v2#page=16) 的双模槽，以及 LD61 §2 以 Drappeau v4 Thm 5.1 为输入的**无权模区间**。本稿不重证外部定理。

记 \(E_{j,\Delta}\) 为 LD57 §1 的嵌套区；\(E_\Delta\) 为其并，\(r=\Delta+\Delta^2\)。在 \(x\le y\le z\le v\) 时 D 为
\[
 \tfrac16-2r\le x\le\tfrac3{14}+r,\qquad
 (y-x)+(v-z)\le2r .
\]
除 D 外，其余区 \(O(\Delta^3)\) 普通质量：A 限前三枚在 \(1/6+O(r)\)，B 限 x,y,v 分别在 \(1/6,1/4,1/3\) 的 \(O(r)\) 带，C 限所有四枚在 \(1/4+O(r)\)。D 自身是 \(O(\Delta^2)\)，见 LD57 §3。这里及以下只用固定有限组 \(\Delta\) 后取 X 充分大。

对实际 j=4,5,6 的输出，在 \(E_{j,\Delta}\) 内以
\[
 \widetilde f(x)=
 c_j f_1(\textstyle\sum x_i)
 +\sum_{\#\mathcal P=2}\left(1-\sum_{B\in\mathcal P}(2^{|B|-1}-1)\right) f_2(x_{\cal P})
 +\sum_{\#\mathcal P=3} f_3(x_{\cal P}),
 \quad(c_4,c_5,c_6)=(6,36,150)                                  \tag{4}
\]
替换真值，其余不动；记整函数为 \(f_\Delta\)。首项来自 [LD56 (2)](true-prime.md)，二块项来自 S (2)：二块的表示出现一次，而每把一个块再分成两个非空块就要减一次。末项中每种三块分组恰一次。故 \(\widetilde f-f_4=\Gamma_4(f)\)（在四素上），且不随宽度变化。若初始函数为 \(f^*={\cal T}_i f\)，(4) 的右边根本不变，故 \(\Gamma_4(f^*)=0\) 在 \({\cal D}_{w_i}\) 上成立。

由 U (2)，对奇模 \(q\le X^{1/2+\Delta}\) 有
\[
 \sum_q\tau(q)^B
 \left|\frac L X\sum_{m\sim X,\ m\equiv h\bmod q} f_\Delta(m)
                   -\frac{C(f_\Delta)}{\phi(q)}\right|
 \ll L^{-A}.                                                     \tag{5}
\]
对多对数多个标签共同求和，先预留节省阶数；各行系数不共同，只在标签读数上相异，先对各原格用 (5) 后再合。新增线性比较只需指数固定，S §2 的格切与跨面价不变；若某项只有总积格，也可直接用 dyad 端点。格可细到刻画阈值组合：固定数目的坐标方向（含所有可能块和与有限线性形式）各有多对数个切点。去 \(1_{(m,q)=1}\) 以 \(p>X^{.165}\) 的公因子支付；重素和固定移端亦同 S。此处没有逐格乘整个主项费率。

对 \(0<\Delta'<\Delta\)，集合 \(E_\Delta\setminus E_{\Delta'}\) **及其被上述各区切出的任何固定多面片**也有 (5)，但只到宽度 \(\Delta'\)。理由是每片已经在前一宽度的例外**外**，逐片用 LD57 §2 真素乘积的证明；边只增常数条。对 \(\Delta\le w_i\) 的三次版，取
\[
 G_\Delta=1_{E_\Delta\setminus{\cal D}_\Delta}
                  +\Delta\,1_{{\cal D}_\Delta};
\]
二次版及 \(\Delta>w_i\) 时一律改取 \(G_\Delta=1_{E_\Delta}\)。于是
\[
 |f_\Delta^*-f^*|\ll G_\Delta,\qquad
 |f_\Delta^*-f_{\Delta'}^*|\ll G_\Delta 1_{E_\Delta\setminus E_{\Delta'}},
 \qquad C(G_\Delta)\ll\begin{cases}
 \Delta^\sigma,&\Delta\le w_i,\\ \Delta^2,&\Delta>w_i.
 \end{cases}                                                     \tag{6}
\]
这里 \(f_\Delta^*\) 表示先定 \(f^*\) 再以 (4) 替换的结果。使用正片 \(G_\Delta\)，并不要求它本身嵌套。

## 3. 边带以外只在误差上付小价

取 \(a\le\rho/100\)，其中 \(\rho=\kappa_{\rm disp}/100\) 为 LD61 §4 的绝对小数；再压 a 使 \(3a\) 符合 LD57。沿 [R97s §2](../lead/hyperbola.md)、[R97t §2](../lead/beyond.md) 及 [R97u](../lead/nested-transfer.md)，用 \(k=n/(st)\) 的上多项式 \(U_j\) 和正误差上包 \(V'_j\)：
\[
 0\le U_j-I\le V'_j,\qquad {\cal E}V'_j\le B_j V_s,\quad
 B_j\le(C/j)^{2j},\quad V_s=\phi(s)\pi(s).
\]
在奇 k 上与各奇 \(p\le Y\) 以 \(\phi(s)/\phi(sp)\) 为命中率的独立模型 \({\cal E}\) 上均可用；除数模 e 到 \(X^{(4j+6)c}\)。用 \(\ell=\lfloor d_+/c\rfloor,\ N=\lfloor a/(16c)\rfloor\)，取 c 小使 \(N>M\)，
\[
 j_0=\begin{cases}1&\ell<32,\\
 \min(N,\lfloor\ell/16\rfloor)&\ell\ge32,\end{cases}
 \qquad \Delta_j=((i+1)/2+\lceil\Lambda\rceil+4j+6)c\le3a.
\]
记 \(f_{[j]}=f^*_{\Delta_j}\)。U (4) 给出精确恒等式
\[
 \begin{split}
 I f^*={}& U_{j_0}f_{[j_0]}+\sum_{j>j_0}^N(U_j-U_{j-1})f_{[j]}\\
 &+(I-U_N)f_{[N]}
 -\sum_{j>j_0}^N(I-U_{j-1})(f_{[j]}-f_{[j-1]})
 +I(f^*-f_{[j_0]}).                                            \tag{7}
 \end{split}
\]
模型同式，各项以 \({\cal E}\) 和 C 分别作用两端，乘 \(1/\phi(st)\)。完整模为 \(ste\)，即使 \(s,e\) 不互素：\(\phi(st)/\phi(ste)\) 仍是所需的模型乘积。第一行全用 (5) 配平。第二行首项的绝对值用 \(V'_N\) 乘粗输出指示；后者在 \(P^->X^{.165}\) 无重输出上恒为 1，可直接用 S (1) 取所有格、非负包 \(V'_N 1_{st\mid n}\)，故模型及真实费用 \(\ll B_N\pi(s)/\phi(t)\)（所有这类断言均按任取加权行合计、另余任意对数省）。中间和先取 \(V'_{j-1}\) 乘 (6) 的非负差片，按前一宽度用 (5)；费用 \(\ll B_{j-1} C(G_{\Delta_j})\pi(s)/\phi(t)\)。

最后一项若 \(\ell\ge32\)，在两端先把 I 换 \(U_{j_0}\)，误差用 \(V'_{j_0}\)。此时所需的 \(f^*-f_{[j_0]}\) 与 \(G_{\Delta_{j_0}}\) 都是**真四至六素的多面片**。每片都有一个子积指数在 \(3/7+\epsilon\) 与 \(4/7-\epsilon\) 间：A 取前三，B 取第一配第四，C 任两枚，D 取第一配第四。所有素轴均 \(>X^{.165}\)。所以对恰好两槽 \(q_1=sp,\ q_2=te/p\)（p 取 d 中最大素或 1），可用 Maynard I v2 Prop.8.1；其 (1.3)–(1.4) 条件按 R97s §2，\(z=\log_Xe\le d/2,\ z\le a/2\)，两式左指数 \(\le 1-32c,\ <3.88\)。先切各素 dyad，所有额外线性比较都化为该命题的有星求和；严格比较可在有限整数支撑移动阈值或用补集。不使用“对 P 有分布就自动对真因子配置有分布”。于是 \(U_{j_0}\) 项两端配平，只付 \(O(B_{j_0} C(G_{\Delta_{j_0}}))\) 倍行模型。

若 \(\ell<32\)，记 \(D_0'\) 为 t 内所有 \(\le X^\rho\) 素幂之积。若 \(\log_X D_0'\ge(64+2\Lambda)c\)，照 LD61 §3 取 \(D_0\mid D_0'\)，换槽 \(q_1=sD_0,\ q_2=te/D_0\)；(1.3)–(1.4) 同样成立，故也只付上述误差。两处 Prop.8.1 只用于例外片，主项一律保留有限 C。

## 4. 轻微部与合价

剩 \(\ell<32,\ \log_XD_0'<(64+2\Lambda)c\)。最后一项的模型由 (6) 直接付；实际以 \(I G_{\Delta_1}\) 收。由于这里 \(G_{\Delta_1}\) 非负且只取上述固定粗四至六素片，[LD61 (2)](dispersion.md) 的证明直接适用：最小轴仍在 \(X^{.164}\) 至 \(X^{.251}\) 内、其余因子合成另一轴、非主小导用最小真素轴 SW；片上的跨边格、系数、固定 h 及 q 无权均未变。特别**不是**把已合计的 \(F_\Delta-P\) 的有号分布按颜色拆成任意片的分布。按 LD61 §4，先舍 t 的后验行选择，对 \(t=D_0'l\) 的 l 保留
\[
        (1-b)/2-32c-\log_XD_0'\le\log_Xl
                 \le(1-b)/2+\Lambda c-\log_X D_0'.
\]
对 k 与 l 分别用 \(U_1,\widetilde U_1\) 两次非负上包，才展开为 \(e,f\)，在 \(r=sD_0'ef,\ q=l/f\) 上用该无权分散。全部 s,i,D 选择只作用于短 r 和 q 的一个区间。主值按 LD61 (6)–(7) 先合 e 后合 l，上限
\[
 \ll_R c(1+\Lambda)^{R+1}\sum_s g_s\pi(s)C(G_{\Delta_1}).
\]
这正是 (3)；本步不要求手中已有某一张真 P 的总价。

合并细节：每个总模的分解至多固定除数幂，列表 i、\(\ell\)、j 在固定 c 时有限，所有 \(R^{\Omega(t)}e^{d_+/c}\) 在此时有界，故所有分布余合计任省对数幂，按 R97s 的 Cauchy 处理模重即可。若 \(g_s\le2.1^{\Omega(s)}\)，先在原式截到 \(L^{B'}\)：R97s (2) 的粗双根界本就只要求 \(m\) 通过 \(X^{.01}\) 的粗筛，在本表上照样可用，故 \(2.1^{5/4}<3\) 的 Euler 尾可付，\(B'\) 依目标选择。所有标签按格叠加时，先在每一行取单位圆相位，故收绝对上包 (6) 时没有格数乘子。

按 R97t (3)，每个 s 和 \(\ell\) 档的 t 模型价
\(\sum R^{\Omega(t)}/\phi(t)\ll_R c(1+\Lambda+\ell)^{R+1}\)。提出 (3) 的因子后，\(\ell<16(j+1)+32\) 时的损失至多
\[
 C_R e^{\ell+1}(\ell+1)^{R+1}(j+1)^\sigma
       \big(1+c^{-1}1_{\{j>M\}}\big)
\]
乘相应 \(B_{j-1}\) 或 \(B_j\)，小首档可用 1。因 \(\Delta_j\ll(j+1)(b+c(1+\Lambda))\)，且 \(c^{-1}\le e^j\) 当 \(j>M\)，故全可和。若 \(j_0=N\) 而 \(\ell\) 仍大，及终项 \(B_N\)，一律用 \(B_N e^{1/c} c^{-R}=O_{J,R}(c^J)\)（每个固定 J）。至此 (3) 得证。

## 5. 回到不计阶数的半截有号和

令 \(s=1,\Lambda=0,\ R=1\)。则 \(w_0=w\)，
\(L\pi(1)/\mathfrak S\sim e^{-\gamma}/c\)。对 (3) 逐 t 乘 \(\mu(t)\) 求和，一律先取 X 极限。粗 n 上两个截点 \(\sqrt X,\sqrt n\) 的差按 R97s (2) 的粗筛和 \(\sum_{\sqrt X\le t\le\sqrt{2X},\,P^-(t)>Y}1/\phi(t)=o_c(1)\) 支付，后式为固定阶 Mertens，素幂尾无影响。模型中
\[
 \sum_{t\le\sqrt X,\,P^-(t)>Y}\frac{\mu(t)}{\phi(t)}
 \ \longrightarrow\ \rho_{\rm Dickman}(1/(2c))=O_J(c^J)
\]
见 R97t (5)–(6) 的 \(z=-1\) 或固定阶容斥。普通 \(C(f^*)\) 一致有界，故 \(\limsup_X|T_X(f)|\ll c^2,\ \limsup_X|T_X({\cal T}_0 f)|\ll c^3\)。取 \(f=P_j\) 后 (2) 正是 \(v_j\)，故
\[
 T_X(P_j)+v_j T_X(1_{{\cal D}_w})=O(c^3)+o_{X;c}(1).
\]
这给出 (1) 的前两行与第三行首项。细格版本同样允许每个普通格独立相位（有限 X 上先选后算），映射是 (2) 而非单一常向量。

在 \({\cal D}_w\) 内，四素中任意单枚指数都小于 .34，最小两枚之和 \(<.43\)。配对的三种 \(2+2\) 里，只有两种各取一小一大，它们的两块之差不超过 \(2(w+w^2)\)；总和是 \(1+O(1/L)\)。所以 \(Q_w\) 在四个 \(1+3\) 项均读 0，在三个 \(2+2\) 项恰读两次 1。即 \(\Gamma_4(Q_w)=-2,\ \Gamma_4(P_1+3Q_w)=0\)。由三次版立即得 (1) 末项。这里两个合并块在计算中只是**读格的坐标**，在 \(T_X(Q_w)\) 中则真是两枚素数，区别由 (4) 的换基担保。

固定差 2 目标仍需真合数的有号余量。保留二次量的整个向量，不会给出 \(T_X(P_1)\) 里的孪生项单独下界。有限核验见 [face62.py](face62.py)，不代替分布输入。
