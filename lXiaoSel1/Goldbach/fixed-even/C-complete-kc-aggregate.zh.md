# C　先在同一个整数上合并所有标记的检验

[逐矩形稿](C-complete-kc-rank.zh.md) 留下一个问题。同一个 \(q\) 的各个标记，甚至不同平移的各个表示，先带符号相加，能否低代价形成真素数的下权？下面给出标记合并后的分布估计，并处理只要求总和非正的合数位置。本页不用 GRH。

## 1　对象和两个结论

令 \(N\to\infty,\ L=\log N,\ I=[N/4,3N/4]\cap\mathbb Z\)。设任意有限多个指标 \(j\) 给出整数 \(h_j\)，\(0<|h_j|\le2N\)，实数 \(A_j\ge1\)，正整数集 \(\mathcal A_j\subset[A_j,2A_j]\)，以及有界复系数 \(\gamma_j(a),c_j(z)\)，其中 \(z\in\mathbb Z\)。置
\[
 F(q)=\sum_j\sum_{\substack{a\in\mathcal A_j\\a\mid q-h_j}}
       \gamma_j(a)c_j((q-h_j)/a),\qquad
 C_j=\|\gamma_j\|_\infty\|c_j\|_\infty .
\]
允许所有系数随 \(N\) 改变，不要求 \(F\) 本身具备任何乘法性质。负 \(z\) 或不跟 \(N-h_j\) 互素的 \(z\) 可在 \(c_j\) 中置零。置 \(A_*=\min_j A_j\)，并假设 \(\max_j A_j=N^{o(1)}\)。第一个结论还允许一段正幂长度，见第 2 节。

**大素因子的分布。** 设 \(0<\lambda<\beta<1/2\) 固定，\(\mathcal P=\{p\text{ 素数}:N^\lambda<p\le N^\beta\}\)。有
\[
 \boxed{\displaystyle
 \sum_{p\in\mathcal P}
    \left|\sum_{\substack{q\in I\\p\mid q}}F(q)
             -\frac1p\sum_{q\in I}F(q)\right|
       \ll_{\lambda,\beta} N\sum_j C_j A_j^{-1/2}.}               \tag{1}
\]
特别地，如果仅要求
\[
 \Re F(q)\le0\quad(q\in I,\ \exists p\in\mathcal P,\ p\mid q),
 \qquad \Re\sum_{q\in I}F(q)\ge bN/L,
\]
其中 \(b>0\) 固定，则
\[
               \sum_j C_j\gg_{\lambda,\beta,b}\sqrt{A_*}/L .    \tag{2}
\]
这是因为 \(\sum_{p\in\mathcal P}1/p=\log(\beta/\lambda)+o(1)>0\)。
任何有号素数下权 \(\Re F(q)\le1_{\mathbb P}(q)\) 都满足第一项条件。事实上只需各个 \(p\) 的整列实部和非正。允许其他合数位置随意取值。

**在整个区间上近似真素数。** 若
\[
 \|F-1_{\mathbb P}\|_{\ell^2(I)}
 \le \delta\|1_{\mathbb P}\|_{\ell^2(I)},\qquad 0\le\delta<1/\sqrt2 ,
\]
则对任何固定 \(0<\omega<1/2\) 有
\[
                  \sum_j C_j\gg_{\delta,\omega}
                            A_*^{1/2-\omega}/\sqrt L.             \tag{3}
\]
若另有 \(\tau(a)\le C\) 对所有标记成立，则允许 \(\omega=0\)，常数可依赖 \(C\)。同样的系数下界也适用于 \(F\) 支撑在 \(I\) 内真素数上、\(\Re\sum_{q\in I}F(q)\ge bN/L\) 的情况，不要求各项分别支撑在素数上。

## 2　证明 (1)

在左端逐素数取补偿相位，归结为对所有 \(|v_p|\le1\) 一致控制
\[
 T(q)=1_I(q)\sum_{p\in\mathcal P}v_p(1_{p\mid q}-1/p),
 \qquad\sum_q F(q)T(q).
\]
固定一组 \(j\) 并省去下标。取行 \(a\) 与整数列 \(z\)，记 \(U_{a,z}=T(h+az)\)。全部非零列落在 \(|z|\le3N/A\) 中。对任意 \(a,b\)，求内积的 \(z\) 区间是两条实区间的交，至多 \(O(N/A)\) 个整点。由于 \(p>2A\)，每个条件 \(p\mid h+az\) 在 \(z\bmod p\) 给一个根。两份 \(T\) 展开后，对每对不同素数 \(p,r\)，完整周期平均为 0，取整误差 \(O(1)\)，由展开四项后逐一数同余根得到。相同素数时，完整平均为
\[
             \frac{1_{p\mid h(a-b)}}p-\frac1{p^2}.
\]
对角平均总和为 \(O_{\lambda,\beta}(1)\)。当 \(a\ne b\)，\(h(a-b)\ne0\)，绝对平均总和至多 \(O_\lambda(N^{-\lambda})\)，因为此整数在所取素数段内只有 \(O_\lambda(1)\) 枚素因子。每对行另有取整总误差 \(O(N^{2\beta})\)。因此
\[
 \|UU^*\|_{\rm op}\ll_{\lambda,\beta}
     \frac NA\left(1+A N^{-\lambda}\right)+A N^{2\beta}
       \ll_{\lambda,\beta}\frac NA .
\]
这一节实际上只需 \(2A<N^\lambda,\ A^2N^{2\beta}\le N\)。对该组的 \(\gamma,c\) 作 Cauchy 即得
\[
 \left|\sum_{a,z}\gamma(a)c(z)U_{a,z}\right|
 \le \|\gamma\|_2\|U\|_{\rm op}
         \|c\|_{\ell^2(|z|\le 3N/A)}\ll_{\lambda,\beta} C_j N/\sqrt A .
\]
逐组相加即证 (1)。相位在合并后选择，所以已经允许同一整数上的不同表示互相抵消。

## 3　全部大分母的共同测试

以下证明 (3)。固定 \(0<\epsilon<1/4\)，使 \(u=1/2-2\epsilon>\delta^2\)，置 \(Y=N^\epsilon,\ Q=N^{1/2-\epsilon}\)。用同一个
\[
 W(q)=1_I(q)\sum_{Y<d\le Q}\frac{\mu(d)c_d(q)}{\varphi(d)},\qquad
 H=\sum_{Y<d\le Q}\frac{\mu^2(d)}{\varphi(d)}
    =uL+O(1).
\]
这里 \(c_d(q)\) 为 Ramanujan 和，与系数列分开。最后一步见 [逐矩形稿第 2 节](C-complete-kc-rank.zh.md) 的卷积计算，取互素参数 1。每个 \(q\in I\) 的素数上 \(W(q)=H\)，且
\[
                   \|W\|_2^2=|I|H+O(Q^2 N^{o(1)}).
\]
式中 \(|I|\) 为整点数。完整周期只允许相同分母配对，取整误差按
\(c_d(q)=\sum_{s\mid d,\ s\mid q}\mu(d/s)s\) 展开即得。由素数定理，
\[
 \frac{\langle W,1_{\mathbb P}\rangle}
      {\|W\|_2\|1_{\mathbb P}\|_2}=\sqrt u+o(1),\qquad
 \Re\langle W,F\rangle\gg_\delta N .
\]
若 \(F\) 在 \(I\) 上只支撑在素数上且实部总量 \(\ge b N/L\)，最后一式直接由 \(H\) 得到。

固定一组 \(j\) 并省略下标。令 \(V_{a,z}=W(h+az)\)。需要处理 \(d\) 与 \(a\) 的公因子，使得所有行仍用同一 \(W\)。因 \(d\) 平方自由，将之唯一写成 \(ef\)，其中 \(e\mid\operatorname{rad}(a),\ (f,a)=1\)。由 \(c_e(h+az)=c_e(h)\) 及 Ramanujan 和的乘法性，
\[
 V_{a,z}=1_I(h+az)\!\sum_{\substack{Y/(2A)<f\le Q\\(f,a)=1}}
   \frac{\mu(f)c_f(h+az)}{\varphi(f)}\,w_a(f),\qquad
 w_a(f)=\sum_{\substack{e\mid\operatorname{rad}(a)\\Y<ef\le Q}}
          \frac{\mu(e)c_e(h)}{\varphi(e)} .
\]
有 \(|w_a(f)|\le\tau(a)\)。置 \(D_A=\max_{a\in\mathcal A}\tau(a)\)。按 [逐矩形稿第 3 节](C-complete-kc-rank.zh.md) 同一计算，在每两行支撑的交区间内，完整周期平均为
\[
 \sum_{\substack{Y/(2A)<f\le Q\\(f,ab)=1}}
      \frac{\mu^2(f)c_f(h(b-a))}{\varphi(f)^2}
          w_a(f)\overline{w_b(f)}.
\]
逐对取整误差 \(O(D_A^2Q^2 N^{o(1)})\)。对角平均 \(\ll D_A^2 L\)。对不同两行，因 \(0<|h(b-a)|\le N^{1+o(1)}\)，绝对平均为
\[
         O\big(D_A^2(2A/Y)^{1/2}\exp(O(\sqrt L))\big)
\]
（逐素数的绝对级数在乘上 \(f^{1/2}\) 后因子为 \(1+\sqrt p/(p-1)\) 或 \(1+\sqrt p/(p-1)^2\)）。因此
\[
       \|V\|_{\rm op}\ll D_A\sqrt{NL/A},\qquad
       |\langle W,F\rangle|
              \ll N\sqrt L\sum_j D_{A_j} C_j A_j^{-1/2}.
\]
最后一句按第 2 节取各组列向量的平方和再相加。用 \(D_{A_j}\ll_\omega A_j^\omega\)，即得 (3) 的两个版本。

## 4　适用范围

在 [标记稿](C-complete-kc-marked.zh.md) 的 \(e^{L^\alpha}\) 起始带且固定标记数 \(k\) 时，标记均平方自由、\(\tau(a)=2^k\)，最小乘积超过任意固定对数幂。原标记带可以分成 \(O(L)\) 个倍长段，分段后系数代价至多多付该因子。因此在这些带上，即使任意多个非零平移的有号展开先汇总在同一 \(q\)，只要最终要形成 (2) 的有号下权或 (3) 的近似权，固定对数幂的系数预算都不够。若允许 \(h=0\)，且 \(A\) 足够大，\(q=az\) 是乘积，(1) 的余数重合分析失效。若改用仅为固定对数幂大小的标记，须代入 (2)、(3) 的实际常数比较，不能一概排除。

尚未涵盖的情形是只需在 \(x=N-q\) 又满足某个算术条件时才要求合数处非正，或利用多项的误差相关性取代三角不等式。特别是只在 \(x\) 为素数的点上要求该下权，(1) 没有额外的 \(1_{\mathbb P}(N-q)\) 因子，无法推出 (2)。因此这里得到一条实际分布估计和相应的费用限制，并未排除指定偶数无表示。
