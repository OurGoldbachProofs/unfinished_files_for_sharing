# R76c · QSSXHH 01–13：Lean 路径核对与一个真实差 2 的有号截面

固定仓库 [QSSXHH/new-paper-drafts，dd2038c428226add4750f14f8ba83c4c72c4d658](https://github.com/QSSXHH/new-paper-drafts/tree/dd2038c428226add4750f14f8ba83c4c72c4d658)。以下只对这个提交负责，不外推到组织别的库或未提交材料。不是作者结论的独立背书。

## 1. 文件类型与归档

直接读取[递归树](https://api.github.com/repos/QSSXHH/new-paper-drafts/git/trees/dd2038c428226add4750f14f8ba83c4c72c4d658?recursive=1)，truncated=false，2,093 项，其中 47 个目录、2,046 个普通文件，没有 gitlink 或符号链接。完整后缀计数是 476 md、447 tex、327 pdf、469 py、170 txt、138 log、12 json、2 jsonl、2 zip、1 c、1 js、1 .gitignore。逐个 ZIP 只读目录元数据和本地文件头的名称，两者核对；未解压成员、未运行仓内脚本。

| 仓内末段 | Git blob | 目录记录 |
|---|---|---|
| 01…/投稿包_v0.8.1/arxiv_upload.zip | 8790573d9750445be7d5881dc8c1ae2772f5cd63 | 1 个 main.tex |
| 01…/根文章.zip | 35723f7557c7364f58fd45cb5d0843b1cf04cc78 | 1 目录、9 py、7 log、4 txt、1 md、12 json、2 pdf、1 tex |

完整相对路径、文件散列与归档名清单；供持有该 Git 镜像者使用的复核脚本。本次核对走 GitHub 原始树和 blob 接口，不是运行该镜像脚本。没有发现 Lean 源、olean/ilean、lean-toolchain、Lake 工程入口或归档内同名文件。**可定位的仓内 Lean 证明文件为 0**，所以不存在可列报的 fully-qualified Lean 声明、依赖闭包、axiom 输出或重放通过记录。文本提到外部 Lean 读者，见 [README L7–12](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/README.md#L7-L12)；它和 469 个 Python 文件都不能作 Lean 验证依据。这不是对非标准后缀文本内容的断言。

## 2. 方法逐项分流

固定提交主 TeX 的行号如下。每项是原稿的声明或接口，不是本项目证明或接受相关外部假设。本表覆盖 01–13 编号和 12 的另一主稿，并非核完全部 447 份 TeX；下节只调用 04 一个具体条款，且把依赖分开。把带“GRH”文字的路线按**外部依赖未在该库核实**处理。

|编号、原行|数学对象与量词|在 \(n+h_0\) 真素、\(h_0=\pm2\) 单点上可替代的部分 / 缺口|
|---|---|---|
|01 [L100–108](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/01_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98I%EF%BC%88%E8%B5%B7%E5%A7%8B%E6%80%A7%E6%96%87%E7%AB%A0%EF%BC%89/goldbach_automatic_I.tex#L100-L108)|自动机、局部零集。\(p<N\) 的 \(a(N-p)\) 逐 N；两素为密度一 N；三素逐 N。|可筛数字局部障碍；两素既有例外集，又是和而非差。|
|02 [L38–49](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/02_Zeckendorf%E6%95%B0%E5%AD%97%E5%92%8C%E7%9A%84%E4%BA%8C%E5%85%83Goldbach%E5%9E%8B%E6%B8%90%E8%BF%91%E5%BC%8F/zeckendorf_binary_v1.1.1_submit.tex#L38-L49)|Zeckendorf 旋转反射，所有 \(N\ge2,\vartheta\in\mathbb R\)，指数 \(N^{1-c\|\vartheta\|^2}\) 带四次对数。|计 \(z(N-p)\) 的相位；不是 \(\Omega(p-2)\)，无带符号素因子截断。|
|03 [L45–52](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/03_%E5%88%86%E5%BD%A2Goldbach%EF%BC%88%E5%8D%81%E8%BF%9B%E5%88%B6%E7%BC%BA%E4%BD%8D%E6%95%B0%E5%AD%97%EF%BC%89/missing_digit_goldbach_v3.1.1.tex#L45-L52)|十进制固定缺一位；反射 Maynard 圆法，局部因子 \(5/6,10/9\)。|第二项为缺位整数，不是指定轴的真双素或其减素。|
|04 [L164–175](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/04_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98II%EF%BC%9A%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%A4%A7%E8%AE%BA%E6%96%87%EF%BC%89/goldbach_automatic_II_v2.0.2_main.tex#L164-L175)、[L228–253](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/04_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98II%EF%BC%9A%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%A4%A7%E8%AE%BA%E6%96%87%EF%BC%89/goldbach_automatic_II_v2.0.2_main.tex#L228-L253)|自动序列的素数 BV 与陈氏筛；自动条件下 \(p+2=P_2\) 仅至多二素；正文另列引用的内部文件。|**有真实的差 2 截面**见 §3。数字序列本身的 level 1（[L188–203](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/04_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98II%EF%BC%9A%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%A4%A7%E8%AE%BA%E6%96%87%EF%BC%89/goldbach_automatic_II_v2.0.2_main.tex#L188-L203)）不是素数权下的 level 1。|
|05 [L98–106](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/05_%E5%A4%A7%E8%BF%9B%E5%88%B6%E4%B8%8B%E5%B8%A6%E6%95%B0%E5%AD%97%E6%9D%A1%E4%BB%B6%E7%9A%84%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%8E%9F05%E4%B8%8E%E5%8E%9F08%E5%90%88%E5%B9%B6%EF%BC%89/chen_digital_conditions_large_bases_v1.0.1_submit.tex#L98-L106)、[L153–169](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/05_%E5%A4%A7%E8%BF%9B%E5%88%B6%E4%B8%8B%E5%B8%A6%E6%95%B0%E5%AD%97%E6%9D%A1%E4%BB%B6%E7%9A%84%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%8E%9F05%E4%B8%8E%E5%8E%9F08%E5%90%88%E5%B9%B6%EF%BC%89/chen_digital_conditions_large_bases_v1.0.1_submit.tex#L153-L169)|大进制 \(b\ge b_0\)，缺位或两位和类；后二者模 \(2\le m\le b-2\) 并有局部条件。|固定 N 的 \(N-p\) 为至多二素，没有 \(\Omega=1,2\) 的差。|
|06 [L150–178](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/06_Zeckendorf%E6%95%B0%E5%AD%97%E5%92%8C%E7%9A%84%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86/zeckendorf_chen_v0.2.3_submit.tex#L150-L178)|Zeckendorf 模 \(m\ge2\) 任意类，\(p+2\in P_2\)，单边数字条件下分别给下界。筛参数 \(v_0=10.5,\delta=.005\)。|确有一个方向的移位样本，但下界不是二备选的符号偏差；不可把两种不同类的下界相减。|
|07 [L140–148](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/07_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98III%EF%BC%9A%E4%B8%A4%E4%BE%A7Thue-Morse%E6%9D%A1%E4%BB%B6%EF%BC%88C2%EF%BC%89/goldbach_automatic_III_C2_v1.2_submit.tex#L140-L148)|双 Thue–Morse、进位与窗口；借 GRH 的 \(r=O(\log\log N)\)，另一支要求每窗口充分变位才到 \(r=7\)。|反射 \(p+P_r\)；二进制相位与 Ω 奇偶不可替换。|
|08 [L58–67](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/08_Zeckendorf%E6%95%B0%E5%AD%97%E5%92%8C%E4%B8%A4%E4%BE%A7%E6%9D%A1%E4%BB%B6%E7%9A%84Goldbach%E9%97%AE%E9%A2%98/zeckendorf_twosided_goldbach_v0.5.1_submit.tex#L58-L67)|固定 \(m\ge2\) 的双 Zeckendorf；加性扭曲 PNT；例外 \(O(X^{1-\delta})\)。|主项仍乘未限制的 Goldbach 计数；不隔离固定差 2。|
|09 [L46–54](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/09_%E8%BF%91%E4%BC%BCCantor%E7%B4%A0%E6%95%B0/approx_cantor_primes_v2.2.1.tex#L46-L54)、[L110–127](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/09_%E8%BF%91%E4%BC%BCCantor%E7%B4%A0%E6%95%B0/approx_cantor_primes_v2.2.1.tex#L110-L127)| \(Q=3^m,k=\lfloor\beta m\rfloor\) 的倒数三进制尾；单素幂零密度。稿称无计算支 .5114、附树计算至 .5150。|控制特选余类下的一端素数，不给 \(rs+2\) 或 Ω 截断；本轮没有重做其计算。|
|10 [L38–50](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/10_Thue-Morse%E5%AF%BC%E6%95%B0%E7%9A%84Fourier%E6%80%A7%E8%B4%A8%EF%BC%88%E7%9F%AD%E6%96%87%EF%BC%89/tm_derivative_fourier_v1.1.1.tex#L38-L50)、[L69–71](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/10_Thue-Morse%E5%AF%BC%E6%95%B0%E7%9A%84Fourier%E6%80%A7%E8%B4%A8%EF%BC%88%E7%9F%AD%E6%96%87%EF%BC%89/tm_derivative_fourier_v1.1.1.tex#L69-L71)|Thue–Morse 导数的 Fourier 峰值对位移 c **平均**；另有循环 \(U^3\) 估计。|不能指定 \(c=2\)，也未插入素数和大最小素因子条件。|
|11 [L62–72](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/11_%E8%87%AA%E5%8A%A8%E6%9D%A1%E4%BB%B6%E4%B8%8B%E7%9A%84%E7%B4%A0%E6%95%B0%EF%BC%9ALinnik%E2%80%93Goldbach%E4%B8%8EPS%E7%B4%A0%E6%95%B0%EF%BC%88%E9%A2%98%E7%9B%AE%E5%BE%85%E5%AE%9A%EF%BC%89/automatic_primes_linnik_ps_v0.3_submit.tex#L62-L72)、[L123–145](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/11_%E8%87%AA%E5%8A%A8%E6%9D%A1%E4%BB%B6%E4%B8%8B%E7%9A%84%E7%B4%A0%E6%95%B0%EF%BC%9ALinnik%E2%80%93Goldbach%E4%B8%8EPS%E7%B4%A0%E6%95%B0%EF%BC%88%E9%A2%98%E7%9B%AE%E5%BE%85%E5%AE%9A%EF%BC%89/automatic_primes_linnik_ps_v0.3_submit.tex#L123-L145)|Linnik–Goldbach 加 62000 个 2 的幂（大弧借 GRH）；另有 \(1<c<1+\varepsilon_0\) 的 PS 素数数字统计。|不能消去额外加项，也未计算大轴半素与素的差值。|
|12 [L25–39](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/12_Ostrowski%E8%BF%9B%E4%BD%8D%E8%B0%B1%E9%9A%99%E4%B8%8E%E5%85%B1%E6%8C%AF/ostrowski_carry_spectral_gap.tex#L25-L39)、[L45–56](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/12_Ostrowski%E8%BF%9B%E4%BD%8D%E8%B0%B1%E9%9A%99%E4%B8%8E%E5%85%B1%E6%8C%AF/ostrowski_carry_spectral_gap.tex#L45-L56)|Ostrowski 进位相位格、逐固定 Gowers 阶；两素角窗的 \(\beta<1/4\) 分支有目标例外。|固定阶数字谱隙不产生 \(\Omega\) 加权；角窗宽不是 \(P^-\) 的幂门槛。|
|12 附主稿 [L28–40](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/12_Ostrowski%E8%BF%9B%E4%BD%8D%E8%B0%B1%E9%9A%99%E4%B8%8E%E5%85%B1%E6%8C%AF/chen_exact_rosser_proof_v1.01.tex#L28-L40)|反射 Rosser 权半级以下，二素补项可限至 \(N^{.082}\) 以上。|固定和 \(N\)，.082 不可换成 .302。拆开符号对与真分离轴的差别另见 [R74c](../../round74/correlation/qssxhh-separated.md)。|
|13 [L136–138](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/13_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98IV%EF%BC%9A%E4%B8%A4%E4%BE%A7%E6%9D%A1%E4%BB%B6%E7%9A%84%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86/goldbach_automatic_IV_v1.8.1.tex#L136-L138)|双数字类 + 进位窗口 / 盒 + 陈氏筛。\(N=p+P_2\)，有依赖 GRH 的分支，也有稀例外或附加假设分支。|两侧数字同时指定不等于 \(\Omega=2\) 与 1 分层；无每固定 \(h_0\) 的有号余估计。|

## 3. 真有号 S 的截断：04 可用在数字分色，但不能付高模

### 3.1 同一样本的分拆与可计算主项

\(h_0=\pm2\) 分开取；下式所有和的外层均为 \(X<n\le2X,\ p=n+h_0\) 真素。记 \(L=\log X,\ H=\mathfrak S_2 X/L^2\)，归一同 [cap.md](cap.md)。令 \(1/4<a<\theta<1/2\)，考察 a=.302，\(\theta=.32\) 或 a=.265，\(\theta=.32\)。置 \(z=X^a,D=X^\theta,\ Y=1_{P^-(n)>z}\)。写 \(G=\sum Y1_{\Omega=3}\)，\(S=\sum Y(1_{\Omega=2}-1_{\Omega=1})=2C-T\)，其中 C 是幸存双素数，T 为幸存的一、二素合计，均为原始计数。令
\[
   N(n)=\sum_{\ell\mid n,\ \ell\ \mathrm{prime},\ z<\ell\le\sqrt n}1 .
\]
一素、二素、三素时，N 依次为 0、1、3，第三种只可能因重素而偏差（最大因子 \(\le2X/z^2<\sqrt X\)）。重素总量 \(O(X/z)=o(H)\)。因此
\[
 S=\sum Y(2N-1)-5G+o(H).
\]
展开 \(Y=\sum_{d\mid n,\ P^+(d)\le z}\mu(d)\)（含 1）。保留总模 \(d\) 或 \(\ell d\le D\) 的部分，记为 \(S_{\le D}\)。其余原式原号记 R。因为 \(D<z^2\) 且 \(D<\sqrt X\)，保留项**完全**是
\[
 S_{\le D}=\sum_n\sum_{d\mid n,\ d\le D}\lambda_d,\qquad
 \lambda_d=-\mu(d)(1+1_{P^+(d)>z}), \quad P^+(1)=1.              \tag{1}
\]
此处 n 和仍带真素条件，模均可限奇数，素数类为 \(p\equiv h_0\pmod d\)。这并非把素因子支撑偷换成数字权。

普通 [Bombieri–Vinogradov 与大筛](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) 即无条件给
\[
 S_{\le D}/H=1/\theta+o(1).                                     \tag{2}
\]
具体地，令 \(M(y)=\sum_{e\le y,\ 2\nmid e}\mu(e)/\varphi(e)\)。BV 主项是移后 dyad 的对数积分差乘
\[
 \sum_{d\le D,\ 2\nmid d}\frac{\lambda_d}{\varphi(d)}
   =-M(D)+\sum_{z<\ell\le D,\ \ell\ {\rm prime}}\frac{M(D/\ell)}{\ell-1}.
\]
这里 \(e\le D/\ell<\ell\)，无需另扣 \(\ell\mid e\)。由 Möbius PNT 及分解
\[
 \prod_{\ell>2}\left(1-\frac{\ell^{-s}}{\ell-1}\right)
    =\frac{V(s)}{\zeta(1+s)},\quad V(0)=\mathfrak S_2 ,
\]
有 \(M(y)\ll_A(1+\log y)^{-A}\) 对每固定 A 成立。确实 V 在 \(\Re s>-1/2\) 绝对收敛：奇素局部因子除去 \(1-\ell^{-1-s}\) 后与 1 的差为 \(O(\ell^{-2-\Re s})\)，另补 2 因子；卷积在 \(\sqrt y\) 处分开即可。故 \(\int_1^\infty M(t)dt/t=\mathfrak S_2\)，由 s 趋向 \(0^+\) 得到。最后素数和可先按 e 交换；对每个 e 用部分求和的 PNT 将 \(\ell\) 和换成 \(du/(u\log u)\)，因 \(u\ge z,\sum_{e\le D}1/\varphi(e)\ll L\)，总误差任意固定对数省。所得积分
\[
 \int_1^{D/z}\frac{M(t)}{\log(D/t)}\,\frac{dt}{t}
   =\frac{\mathfrak S_2+o(1)}{\theta L}
\]
由支配收敛，证 (2)。前面的素数计数误差由 \(|\lambda_d|\le2\)、固定 \(\theta<1/2\) 一次支付。

### 3.2 04 的条件性转用：每个固定 TM 箱各占截面一半

**仅此步以作者原稿为输入**，并非引用 Lean 定理。查 04 的主项定义 [L5611–5622](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/04_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98II%EF%BC%9A%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%A4%A7%E8%AE%BA%E6%96%87%EF%BC%89/goldbach_automatic_II_v2.0.2_main.tex#L5611-L5622)，Theorem \(E_{\rm aut}\)(i) [L5624–5641](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/%E6%96%B0%E8%AE%BA%E6%96%87%E6%88%90%E7%A8%BF/04_%E8%87%AA%E5%8A%A8%E5%BA%8F%E5%88%97%E7%9A%84Goldbach%E9%97%AE%E9%A2%98II%EF%BC%9A%E9%99%88%E6%B0%8F%E5%AE%9A%E7%90%86%EF%BC%88%E5%A4%A7%E8%AE%BA%E6%96%87%EF%BC%89/goldbach_automatic_II_v2.0.2_main.tex#L5624-L5641)。该处带 REVIEW 标记。对固定 q 进制自动序列，其总模 \(d\le x^{\vartheta_1},(d,q)=1\)，任意固定 \(\vartheta_1<1/3\)、任意固定 \(A>0\)，余类与长度取最大，总误差 \(O_A(x/\log^A x)\)，平移参数非负。其 (ii) 的较高范围对权有额外分解限制，**不在此调用**。

取 q=2，\(\theta=.32,\vartheta_1=.325,\ x=3X,\ b=h_0\bmod d\)，外部平移取 0。用固定自动序列 \(a(p)=\tau(p-h_0)\)，\(\tau(n)=(-1)^{s_2(n)}\)，小 p 任意补齐。加减固定 2 的进位从最低位只需有限状态；逆读正规语言后仍为自动序列。两个端点相减，故要去掉 \(\tau\) 的真素和只需估计对应主项。其 \(W_d=2Md\)，M 固定，\(p\equiv h_0\bmod d\) 已经对 d 互素。主项中仅需在 \(m\equiv h_0\bmod d\) 再作固定的 \(2M\) 容斥，乘 \(W_d/\varphi(W_d)\ll\log X\) 并部分求和处理 \(1/\log m\)。

补验这个主项确实足够小。每个非空额外限制合成一个模 \([d,e]\)，其中 \(e\mid2M\)，移位后同样。剥去固定 2 幂余类（\(\tau(2^j n+v)=\tau(n)\tau(v)\)）后，奇模 \(m'\ll_M X^{.32}\)，每个 \(m'\) 仅固定重数。对任意共同截点的 TM 绝对进程和，用加性正交和约分，至多
\[
 O_M(L)\sum_{r\ll_M X^{.32},\,r\ {\rm odd}}\frac1r
   \sum_{b\bmod r,\,(b,r)=1}\left|\sum_{n\in I}\tau(n)e(bn/r)\right|.
\]
将共同区间 I 减成至多 \(O(L)\) 个对齐二进制块，长度 \(Y_0=2^j\ll X\)。对 \(r\le X^{.05}\)，二进制乘积中相邻两项至多 \(16/(3\sqrt3)\)，故单和 \(O(Y_0^{.82})\)，总计 \(O(X^{.87}L^2)\)。其余 \(r\asymp R\)，每块切为两个长度 \(\asymp\sqrt{Y_0}\) 的因子；因 r 奇，乘 2 的幂保持约分分子排列。两侧 Cauchy 与加性大筛得每块每段
\[
  \ll \sqrt{Y_0}\,R+Y_0/R\ll_M X^{.95}.
\]
端点共同；模依赖常数 \(W_d/\varphi(W_d)\) 可在绝对值外放大。故整个主项任意对数省。由 (1)、(2)，若 04 的该条成立，
\[
 \frac1H\sum_{\substack{X<n\le2X,\ n+h_0\ {\rm prime}\\\tau(n)=\pm1}}
       \sum_{d\mid n,\ d\le D}\lambda_d
         =\frac1{2\theta}+o(1).
\]

### 3.3 剩余缺口

对 \(\theta=.32\) 的**未分色**原式，
\[
     S/H=3.125+(R-5G)/H+o(1).
\]
要直接达到 [R76 §1](../lead/signed.md) 的充分条件，.302 处尚需 \(\liminf(R-5G)/H<-3.08850\)，或 .265 处需 \(< -2.52481090704\)。这两条是不同 cutoff 的备选，不可混用。即使把全部固定 TM 格加回，得到的只是原已知的 3.125，不得到 R；数字分色没有把高模误差变小。若只求未分色差额，可把 \(\theta\) 任取接近半级以减小该基线，但不能把不同 \(\theta\) 的 R 当成同一余项。

反例只用于排除逐点换号：\(X=500\)，521 为素数，\(671=11\cdot61\)，两者均过 .302 粗度，523 和 673 也分别为素数；两端二进制数字和奇偶都是“奇、偶”，但 n 的 \(\Omega\) 一奇一偶。只知双 TM 标签连符号都不能逐点恢复。R76c 的其他绝对价格、R75 粗二择一与本节没有重复扣项。
