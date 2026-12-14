# R97r-AD · 不换原采样：平方根处的高粗阻断，以及一个可真删的素×微核

**RIGOROUS_PARTIAL_RESULT（纸证，未跑 Lean）。** 保持 [R97y](../lead/deconvolve.md) 的 \(h=\pm2\) 各自、原 \(f,R,C^*,Y=\exp(L^\kappa)\)（\(\kappa<1/3\)）、真 \(P(qm+h)\)。[AC](adjacent-collar.md) 的相邻宽带双稀项并未全付；本稿利用原 \(f\) 在 0 附近**恰为仿射**，删去其中一个定义明确、可直接按真 H 尺估计的子族。另核 \(\kappa>.5\) 试案，首处停在近根短模的粗度展开。

## 1. \(\kappa>.5\)：全平方的粗门可过，不等于近根模也可过

暂取 \(Y_*=\exp(L^{\kappa_*})\)，任一固定 \(.5<\kappa_*<1\)，只为诊断。先固定原平方的阶 \(J\)，沿 [R97r](../lead/smooth.md) 的真绝对尾及大平方误先控高阶、重素。真 n 为平方自由且 \(\omega(n)\le J\) 时，p=最小素，\(P^-(n)\le Y_*\) 处按 p 是否入除数配对给
\(|R(n)|\ll_{J,f}\log_Xp\)。除 p 外若存在其它素，取最大的一枚 r 真素收 \(r,prM+h\) 的两根上筛；实际 r 至少 \(X^{1/J}\)，固定阶局部积有界。于是归一真平方价
\[
 \ll_{J,f}\sum_{p\le Y_*}\frac{(\log_Xp)^2}{p}
              (1+\log(L/\log p))^{J-2}
 \ll_{J,f} L^{-2(1-\kappa_*)}(1+\log L)^{O(J)}=o(1).
\]
无其它素的真素 n 不会落入小端。再用真阶尾去 \(J\) 限。故可在**全 U 已合起的平方**上删此小端；不能把这项费用发给反演后的各条 q 和。

R97y §2 的原模型短和须在 \(C^*(q)\) 的项上展开真实 \(P^-(m)>Y_*\)。若同法截 \(J_*=2\lceil(\log L)^2\rceil\)，模 \(qe\) 的上界要把 \(e\le\exp(J_*L^{\kappa_*})\) 计入。因此 BV 的无损入口只直接到 \(q\le\sqrt X\exp(-J_*L^{\kappa_*})L^{-B}\)。它与平方根之间不是 AB 的薄带，log 宽是 \(O(J_*L^{\kappa_*})\)，扫这整区间的 BFI \(H\)-价会落在 \(L^{3\kappa_*-1}\) 量级乘 \(\ell\) 幂；不能借 AB 的任意模区间结果说余项小。甚至不求取消的**双粗**上包，在该宽度 w 只给 \(O((w+1)L/(\log Y_*)^2)=O(L^{1-\kappa_*}\ell^2)\) 的 H 价：q 按 R97y (5) 逐素标出 \(\log_Xq\)，粗 Euler 总量 \(\ll L/\log Y_*\)，每个标素的对数长度 w 导出 \(\sum |C^*(q)|/q\ll(w+1)/\log Y_*\)；再固定 q 上筛 m 与真 \(qm+h\)，如 §2。这个只是玩具方法的上包失败，不是原缺带误差下界。Hughes 的 \(\theta<1/2\) 标签在这条高粗门下全为空，亦不能越过这一首关。未取得高粗版去卷积模型。

## 2. 原粗门下的真删区：一枚很大的 p，余核 a 极短

回原 \(\kappa<1/3\)，在 AC 的 \(\mathcal J=(Qe^{L^\sigma},Qe^{L^\gamma}]\) 上用原 \(q,m\) 条件。设 \(q=p a\)，p 真素、\(a\le\exp(L^\chi)\)，\(0<\chi<1\) 固定（由于 q 近 \(\sqrt X\)，p 唯一且 \(v_p=\log_X p>.48\)）。\(R(r)=\sum_{e\mid r}\mu(e)f(\log_X e)\)。[R97r §2](../lead/smooth.md) 的固定平滑在 0 邻域给 \(f(v)=1-\widetilde c v\)，\(\widetilde c=c_0/(1-c_0\mathbf ET)\)；这是**原** f 的恒等式。故 \(R(pr)=R(r)\) 对 \(r\mid a\)，且
\[
      R(r)=\widetilde c\,\Lambda(r)/L\ (1<r\mid a),\qquad
 \boxed{\ C^*(p a)=-2\widetilde c^{\,2}\mu(a)
                           \sum_{\rho\mid a,\ \rho\ {\rm prime}}(\log_X\rho)^2.\ } \tag{1}
\]
亦涵盖 \(a=1\) 的精确零。这里用原 \(\mu^2(qm)=1\) 确认 a 方自由；(1) 不假定 \(\mu(a)\) 随机。

对任意固定 a，p 的区间谐价 \(\ll L^{\gamma-1}\)：区间的 log 长 \(\ll L^\gamma\)，按单位 log 格用 \(\sum_{B<p\le eB}1/p\ll1/L\)，p 的原位置 \(X^{1/2+o(1)}\)。任选 q，m 的 \(X/q\) dyad，先坚持真 \(P(qm+h)\)。对 m 粗到 Y、对 \(qm+h\) 筛到 \(Z=X^{.001}\)：每个奇 \(p_0\le Y\) 有两个异根，2 一个根；\(Y<p_0\le Z\) 只有输出根，若 \(p_0\mid q\) 则没有输出根（\(h=\pm2\)）。这些后者全 \(>Y\)，局部缺因子 \(\prod_{p_0\mid q}(1-1/p_0)^{-1}=1+o(1)\)。按 \((Z^{2^{-i-1}},Z^{2^{-i}}]\) 逐块用偶 Bonferroni 阶 \(2(i+1)\) 的非负上包；所有展开模 \(\le Z^8\)，CRT 取整误 \(\ll Z^8\log Z\)。每块总根强度有绝对上界，漏下一阶的相对价按阶乘可乘收，故真 m 的计数 \(\ll X/(q L^{1+\kappa})\)。参考 \(P_Y\) 同理：改只对输出筛到 Y，再乘 \(\ll L^{\kappa-1}\) 的原参考强度。

最后 \(a\) 不选稀标时值
\[
 \sum_{\substack{a\le e^{L^\chi},\ \mu^2(a)=1\\P^-(a)>Y}}
       \frac{\sum_{\rho\mid a}(\log_X\rho)^2}{a}
 \ll L^{\max(0,\chi-\kappa)} L^{2\chi-2}.
\]
按每个标素单独插入，剩余 Euler 总量 \(\prod_{Y<\rho\le e^{L^\chi}}(1+1/\rho)\)，有标素的对数平方和由 Mertens 付。合并计数，\(\chi\ge\kappa\) 时子族真/参考**各自绝对**价为
\[
 H^{-1}\sum_{\rm child}|C^*(q)|\big(P(qm+h)+P_Y(qm+h)\big)
                           \ll L^{\gamma+3\chi-2\kappa-2}.          \tag{2}
\]
例如原 \(\kappa=1/5,\ \gamma=11/30,\ \chi=3/5\) 的指数 \(-7/30\)，连未采取任何稀标过滤的该子族也可真删。无任意 log 省宣称。c̃ 未重校准。

## 3. 双稀时可宽一步，仍不付整个剩余

用 AC 原四系，顶端到 \(\exp(L^\theta)\)，\(\theta<1/2\) 固定，检查**已剩的双稀项**。逐 q 或逐 m 枚举它的至多 \(4(K_0-1)\) 个可占八度，当作允许列表；放宽要求其确占，但禁止所有其它八度，始终禁止所有 \(\le Y\) 素。列表数 \(L^{o(1)}\)，非条件概率。其中起止不全八度和允许的固定带数只付有界谐质量。q 的 p 在监测带之外，故由 q 稀直接限制 a。若 \(\chi\ge\theta\)，§2 的 a Euler 遂成 \(L^{\chi-\theta+o(1)}\)，标素平方价不变。m 按同样两根上筛，m 的旧拒绝表替成这一个允许列表的补，模型 m 因子 \(\ll L^{-\theta+o(1)}\)；不限制 mx 之外的真素性。对真输出仍筛 Z，参考输出只筛 Y 并乘其原强度；两者计数价同为 \(\ll X q^{-1} L^{-1-\theta+o(1)}\)。因此双稀子族的 (2) 指数立即变为
\[
                    \gamma+3\chi-2\theta-2+o(1).                  \tag{3}
\]
可取任意固定 \(\chi<(3-\gamma)/3\)，只须同时挑 足够大的固定 \(\theta<1/2\) 使指数负并有 \(\chi\ge\theta\)；若 \(\chi<\theta\) 则 a Euler 无 \(L^{\chi-\theta}\) 负收益，直接用 \(L^{o(1)}\)，该小 \(\chi\) 已可由更大的 \(\chi\) 子族覆盖。(3) 扣的是原 AC 双稀中的真/参考同一子集，不能再对全 M 重扣。例 \(\kappa=.2,\gamma=11/30,\theta=.49,\chi=.85\)，得 \(-19/300+o(1)\)。

## 4. 第二枚大素之后，符号不能丢；第一处仍缺的真均值

推广配对：\(q=Ba\) 原方自由，把 B 的大素固定，且对每个 \(d\mid B\) 令 f 在 \([\log_Xd,\log_Xd+\log_Xa]\) 精确仿射（可选避开 \(f\) 固定平滑结点的真正子格）。按 \(q\) 的除数分其 B、a 部，原定义**逐点**给
\[
 \begin{split}
 C^*(Ba)&=\mu(a)C^*(B)+\mu(B)\mu(a)\,{\cal C}_B
                               \sum_{\rho\mid a,\ \rho\ {\rm prime}}(\log_X\rho)^2,\\
 {\cal C}_B&=\sum_{b\mid B}\left(\sum_{d\mid b}\mu(d)g(\log_Xd)\right)^2,\qquad g=-f'.
 \end{split}                                                       \tag{4}
\]
对每个 \(b\) 而言，来自 a 的非空 r 部只有一枚真素时非零，因为 \(\mu*1=0\)、\(\mu*\log=\Lambda\)。B 仅一枚近根素时 \(C^*(B)=0\)，回到 (1)。

但 B 取两枚近 .25 的素，避开原 knots（例如各离 .25 一左一右 \(2\!-\!3\cdot10^{-5}\)），则 \(C^*(B)\) 接近 \(2u(3u-2)\)（\(u=1-f(.25)\in(.51,.652)\)），不为零。即使用 (2)–(3) 同样的方法在 a 微核上先付二次余，原首先缺的是
\[
 \sum_{\substack{(B,a,m)\ {\rm in\ original\ interval,\ rough,\ squarefree}\\
                  \mathrm{double\ sparse,\ B\ two\ true\ primes}}}
  C^*(B)\mu(a)\big(P(Bam+h)-P_Y(Bam+h)\big),                       \tag{5}
\]
或仅真 P 与参考各自的合法有号估计。不能用 \(\mu(a)\) 的普通均值代替：固定 B、m 后素推进的模是 Bm（可至 \(X/a\)），且 a 的**原符号**在内变量。若 \(a\) 只含 \(\log p>L^\theta\) 的素，且 m 未标，Hughes 的可用带不触及它，\(C^*(B)\) 也不给 \(a\) 上小平方因子。把 q、m 反射会把长模门变成另一条不在样本的门；我未找到同真 \(P(Bam+h)\) 保这种符号的替换。禁止从这一阻断推断原长有号量或固定差二本身不可能估计。全门与 R97y.2 数字保持。
