# C：短等差数列中双素数计数的定向先例核查

**结论（2026-12-12，有界检索）。** 已找到与证明核心直接重合的经典输入，以及更早的任意模数短等差列双素数存在性结果；在本次查到并核对的声明中，**尚未找到**在仅假设 Dirichlet GRH 时，同时覆盖任意允许步长、\(O((\log N)^2)\) 个步长、正比例目标及每个成功目标有 \(\gg N/(\log N)^2\) 个平衡双素数有序表示的同一或更强定理。这不是全球无先例证明，也不是优先权、新颖性或正确性结论。尤其 Prachar 的原始论文及其后续工作、其他语言文献仍值得补查。

比较目标以 [C 原稿](C-step-log-square.zh.md) 与 [非作者复核](C-step-log-square-independent.zh.md) 为准，现核其 SHA-256 分别为 `E4214E705F3B665E2D7C1E3150797468BD012F6627738B8D8D75FFB7B62C03E9` 和 `CD064F726F55055BA5989EAF5B64ECF51661791D161EC9E461218AAC67528EDB`。这里把项目采用的 Dirichlet GRH 当作**输入**，不对其独立验证或学界状态作额外判断。原稿中的纸面证明和独立复核不等于 Lean 形式化或文献优先性裁决。

## 精确比较对象

\(N\) 充分大且为偶数，\(L=\log N\)，任意 \(d\ge1\)，任意 \(Z\ge CL^2\) 且 \(dZ\le N/8\)，固定每个方向。统计 \(Z\le z\le2Z\) 中的 \(N\pm dz\)：至少 \(\gg Z\) 个落点分别有 \(\gg S N/L^2\) 个**有序** \((p,q)\)，且两个素数都在 \([N/4,3N/4]\)；\(S\) 是原稿的局部因子，有统一正下界。这里的 \(\gg Z\) 是不同的目标数，每个目标本身又有许多表示，不是将所有表示数合计后只得到一个目标。原稿还有逐开闭子区间的带误差一矩公式，这比上述存在性推论的比较条件更具体。对 \(d\) 和起点不做平均；给定同余类的最小数推论只是在 \(N\asymp d(\log d)^2\) 的特殊应用。单独指定目标仍未解决。

## 已核先例和可用范围

1. **Prachar 的统一模数均方是关键输入的直接先例。** [Goldston–Yıldırım, *Primes in Short Segments of Arithmetic Progressions*, Canadian Journal of Mathematics 50 (1998), p.563, (1.1)–(1.4)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A642B29431D84EB19FB1FD635998E51/S0008414X00019465a.pdf/div-class-title-primes-in-short-segments-of-arithmetic-progressions-div.pdf#page=1) 明确将下述估计归功于 Prachar：在 GRH 下，对每个 \(1\le d,h\le x\)，
   \[
   \sum_{(a,d)=1}\int_x^{2x}\left|\psi(y+h;d,a)-\psi(y;d,a)-h/\varphi(d)\right|^2dy
    \ll xh\log^2(dx).
   \]
   模数不取平均，右端没有额外模数因子；这是与 C 稿 §2 **同阶、同一模数量级的核心均方先例**。原式是 \(\Lambda\) 与硬窗，C 稿用真素数、光滑可变窗且允许 \(h\ge1/100\)；从硬窗转过去需实际处理卷积、端点和素数幂，不能只说两式逐字相同。该文献的 [参考文献 11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A642B29431D84EB19FB1FD635998E51/S0008414X00019465a.pdf/primes-in-short-segments-of-arithmetic-progressions.pdf#page=18) 指向 Prachar, *Generalisation of a theorem of A. Selberg on primes in short intervals*, Debrecen 1974 会议录，1976 年出版，第 267–280 页；本轮未直接读到这篇原论文。1998 论文还有某些依赖孪生素数猜想的渐近式和“几乎所有模数”结果，不能把这些额外条件悄然换成单独 GRH。

2. **Prachar 1976 直接研究移动的等差目标，但窗口较长。** [*Über die Anwendung einer Methode von Linnik*, Satz 1, p.367–372](https://matwbn.icm.edu.pl/ksiazki/aa/aa29/aa2945.pdf#page=2) 在模 \(q\) 的所有 Dirichlet \(L\) 函数 RH 下，研究 \(p_1+p_2=N+hq\)，原声明给 \(0\le h\le(\log N)^B\)、\(3<B<C\)、\(q<N(\log N)^{-C}\) 的存在性，并注明奇偶条件。原文还写了“\(q\) fest”，所以这里不未经核查地把所有隐常数或起始阈值称为对增长模数完全一致。证明中有带指数权的总表示数展开，但本轮没有完成从原文推出 C 稿逐目标表示重数、平衡加数与逐短窗一矩的逐式核验。**这是在移动短等差目标上的重要早期先例，不能只引用 Linnik 的 log⁵ 作为最近先例。**

3. **最小同余类数的早期历史。** [Mikawa, *On Goldbach numbers in arithmetic progressions*, p.361–362](https://projecteuclid.org/journals/tsukuba-journal-of-mathematics/volume-24/issue-2/On-Goldbach-numbers-in-arithmetic-progressions/10.21099/tkbjm/1496164157.pdf#page=1) 介绍 Linnik 在 extended RH 下的 \(G(q,k)\ll q(\log q)^5\)，并在主定理给出**素数模数**下无条件 \(G(q,k)\ll q^J\)，\(J>14/13\)。后者是不同假设和增长率，不推出 log² 窗。Prachar 的上条结果是更接近移动窗口的原始来源。另一份 [2018 文献回顾，第 3–4 页](https://mintas.tj/doc/dissovtjarxiv/6D.KOA-037/disser/kandidat/Khokiev/avtoreferat.pdf#page=3) 将 \(G(D,l)\le D(\log D)^{3+\varepsilon}\) 归于 Prachar 和 Wang Yuan；这是二手归属，Wang 原文及全部隐常数未核，不能视为已完成的原文查重。

4. **步长一的 log² 存在性早已有先例。** [Languasco–Perelli 1994 摘要](https://www.numdam.org/item/AIF_1994__44_2_307_0/) 明确说明 RH 下区间长 \(C\log^2 N\) 必含一个 Goldbach 数，相关历史包括 Kátai 和 Montgomery–Vaughan。[Chirre–Hagen](https://link.springer.com/article/10.1007/s40993-026-00767-6) 给 RH 下显式常数 123；[Vynohradov 2026 v2, Theorem 1](https://hexagonmath.org/pdf/2611.00885v2#page=1) 预印本声称常数 1 的全区间版本。后两者是普通连续区间、普通 zeta RH；不约束目标是预定 \(d>1\) 的同余类。即使在 \(d=1\)，每个 log² 长度区间至少有一个成功目标，也只直接给更长窗口中按块计数的存在性，不能直接得到同一 \(O(\log^2 N)\) 窗内 \(\gg\log^2N\) 个目标或每目标 \(\gg N/\log^2N\) 个平衡表示。Vynohradov 是未核验的预印本声明，不应表述为已审定结论。

5. **Aquila 预印本具有任意步长，但实际误差门槛不同。** [Aquila, *Additive energy and the exceptional set in Goldbach’s problem*, v2, Proposition 3 与 §3, (7)–(8)](https://hexagonmath.org/pdf/2611.01316v2#page=2) 在 Dirichlet GRH 下研究起点和步长一致的异常集合，明确引用上面的 Prachar 均方。其 \(|D|^4\ll L^{12}\sqrt H\,\mathcal E(D)\) 对满足范围的任意步长成立；另在额外步长范围取得 \(L^5\) 因子。用 \(\mathcal E(D)\le |D|^3\) 只给 \(|D|\ll L^{12}\sqrt H\)，因此这一直接推论要 \(H\gg L^{24}\) 才能排除正比例异常；受额外限制的版本对应 \(H\gg L^{10}\)。它控制完全无表示的目标，也不直接给各成功目标的表示重数。预印本限定一个素数落在 \([X/10,X/6]\)，与 C 稿两素数同在 \([N/4,3N/4]\) 的支撑不同；两者不作无条件强弱判断。v2 还提及 Karalis–Cleveland Lemma 8 的相近能量界；本轮只通过 v2 核其转述，未单独核原文。

6. **累计的同余类表示数公式不自动给短窗。** [Bhowmik–Halupczok–Matsumoto–Suzuki, 2019, Theorem 3 和 4，预印本 pp.4–5](https://arxiv.org/pdf/1704.06103#page=4) 对满足同余的 \(\Lambda*\Lambda\) 表示数给累计均值及与 \(L\) 零点的关系。Theorem 3(1) 的绝对误差在 GRH 口径下为 \(O(x^{3/2})\)，可随模数引用其声明的绝对常数；将两个长前缀简单相减时，这个误差在 \(dZ\asymp d\log^2N\) 的最短窗口可能远大于 \(NZ\) 主项。Theorem 1 的某些**反向推论**还使用 Dirichlet 零点不重合假设，不应误称为纯 GRH。该结果的累计尺度、素数幂权和未分配的加数支撑，也不同于 C 稿的短窗计数。

7. **固定两个加数余数的结果具有不同量词。** [Juho Salmensuu, *The Goldbach conjecture with summands in arithmetic progressions*, Theorems 1.1–1.3](https://www.utupub.fi/bitstream/handle/10024/173615/haac008.pdf?sequence=1#page=1) 对两个加数各自指定的剩余类研究到 \(N\) 的绝大多数目标；部分原始声明对模数或余数类允许异常。论文另说明 GRH 可消除某些模数异常，但仍是长区间里的 almost-all 目标，其误差不能自动局部化到每个 \(O(\log^2N)\) 个目标的指定短列。不能仅因两个加数的条件看似更强，就忽略其目标量词的缺口。

## 检索记录与未完成项

- 本地检索 `C-*.md` 中 `Mikawa`, `Vynohradov`, `Prachar`, `Kátai`, `Linnik`, `Halupczok` 等，读取原稿与独审；最初 Windows 路径 glob 一次失败，随后以 `rg -g 'C-*.md'` 完成。
- 网络定向检索：`Goldbach numbers arithmetic progressions GRH log squared many representations Mikawa Katai`；`Goldbach numbers arithmetic progressions short intervals GRH many representations`；`Goldbach N+hq Riemann log primes`；`Goldbach arithmetic progression Selberg squared`；`Primes in Short Segments of Arithmetic Progressions Goldston Yildirim`；并跟随原始论文引用核对 Prachar 1976、Mikawa、Goldston–Yıldırım、Aquila、Bhowmik 等。另查连续短窗、限制各加数余数、累计表示数、Prachar/Wang 的历史回顾。均为有界查询，不能排除未索引原文、旧文献或不同术语下的结果。
- 未直接取得 Prachar 均方原始会议论文、Wang Yuan 1977 原文、Linnik 1952 原文，也未对其全部证明和引文链进行逐行查核；Prachar 1976 的 `q fest` 与模数变化的统一性需进一步核实。暂未能可靠确定指派中缩写 **HN** 对应哪篇定理，不据猜测将其写成已核。新近预印本与第三方自述只按其实际假设和声明归档，未作独立证明审定。
- 更强的单点 Goldbach 表示若依赖额外的 Dirichlet ratios 或零点相关猜想，不是当前仅用 Dirichlet GRH 的同条件先例；如 [Gou–Wang–Xu](https://arxiv.org/abs/2611.18825) 的声明，应先核对其额外假设，再比较，而不能用其结果替换本地输入。

**实际可复用的发现：** 应在现有稿件的均方输入处优先补引用 Prachar / Goldston–Yıldırım，并在相关论述中保留 Prachar 1976 的较长窗口历史。此报告不改动冻结稿、不声称本次数学证明或形式化验收。
