# R97z.1 非作者核：moving-wall.md 40A820D0

**纸审 PASS（原文与推导接口）；非直接真素 BV、非 R97y 加权长尾已付。** 查的是 lead/moving-wall.md SHA256 40A820D0B6A0107EAB4AE41631E43B2920537034548EE6242FA453AEE50CCC49。没有重跑 Lean、重证外部解析定理或把有限试验当主要证据。固定 h=+2 或 −2 各自。本核不与 AE/AF 合并。

## 1. BFI II 印刷陈述与代入

对照 Göttingen 影印 [p.364](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000370/full/1200,/0/default.jpg) 的 A1、Lemma 1(b)，[p.372](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000378/full/1200,/0/default.jpg) 的 (4.1)–(4.2)，[p.384](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000390/full/1200,/0/default.jpg) 的 Theorem 3，[p.385](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000391/full/1200,/0/default.jpg) 的 Theorem 4、A4、Theorem 5，以及 [p.386](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000392/full/1200,/0/default.jpg) 的 (12.2)–(12.4)。p.372 的绝对值在每个 q 的误差外，主项先取单位平均；未允许对 q 改 residue。原文三个条件组如下（\(\mathscr L=\log x'\)、\(KL'M=x'\asymp X\)）：

* Th3 (11.1–3): \(Q\mathscr L^{A_0}<KL'\)，\(K^2L'^3<Qx'\mathscr L^{-A_0}\)，\(K^4L'^2(K+L')<x'^{2-\epsilon}\)；A2/A3 三轴，A1 只对 \(L'\)。
* Th4 (11.6–8): 同第一式，\(KL'^2Q^2<x'^2\mathscr L^{-A_0}\)，\(K^2x'^\epsilon<Q\)；同样 A1 在 \(L'\)。
* Th5 (12.2–4): 同第一式，\(MK^4Q<x'^{2-\epsilon}\)，\(MK^2Q^2<x'^{2-\epsilon}\)；K、M 只需 A2，另一轴 A4 是一个**全整数区间** \([L',L'_1]\subset[L',2L']\)。

对 moving Δ=L^(τ−1)，\(s+t>.5+2\Delta\)、\(Q\le D\asymp X^{.5+\Delta}\) 留 \(KL'/Q\ge\exp(L^\tau-O(1))\)；即任何固定 \(A_0\) 合。其余指数固定分余且 \(Q\ge X^{.5}L^{-C}\)。一般近界 Th4 \(s+2t\le .8562,\ 2s\le .46\)，Th3 \(2s+3t<1.301,\ 4s+3t<1.79\)；专支 \(y\le.24\) 的 \(y+2v\le.91+6\Delta,\ 2y\le .48\)；\(y>.24,v\le.30\) 的 \(2y+3v\le1.40+4\Delta,\ 4y+3v\le1.90+8\Delta\)。较小模可走 p.364 Lemma 1(b) 并把任意固定次对数余取得足大。完整的素格、真素 PNT/SW 和最后一个素数区间足以付 A1 所需的相对 \(\|\beta\|_2\sqrt{L'}\) 比例；附带互素整数只去其实际素因，仍可付。远离半级的成功分支沿 LD56 已核 Maynard 固定参数，未将任一既有固定 \(\epsilon\) 改成趋零。

## 2. 粗替换、有限掩码与范围

本核取 LD56 §2 (4) 的固定超半级粗整数矩为已证输入。只对四素放置的两个困难支，将最大素 V 临时换成 \(\Psi(V)\) 后展开。\(d=d_0d_1\) 中固定 \(R_0=X^{.001}\)，\(d_0>R_0\) 的 Rankin 余是超对数省；\(d_1>R_0\) 按首次前缀、末素素格唯一，保两侧系数乘性、SW 仅需前轴，\(.001-o(1)\le\nu\le .165+o(1)\)。Fouvry 两肩至少 \(\min(.5005,.50125)-o(1)\)，取固定 .0001 余已覆盖 moving D。V 的格、原比较及排序均从两组成分的总标签判定，不在首轴加一条随另一轴变化的剪刀。

在小支 \(d\le X^{.002}\) 时，\(V/d\) 必须取完整空权区间；其它两原真素与 d 合并到 M、另一指定真素到 K，不给 \(V/d\) 补粗门或素权。s、t 的两行给 \(s+t>.535\)，余式分别 \(1.5+3s-t\le1.956\)、\(2+s-t\le1.954\)（再加 \(o(1)\)）。去跨格条件的每条面可选一个正幂变量，含 d 的比较可用 \(V/d\)；成品按固定除数矩一次付薄支撑。未从 \(\Psi\) 的单个 Möbius 展开项偷删未粗整数。

普通四、五、六素余树覆盖：\(W_4\) 有 \(y-x+v-z\le6\Delta\)；\(W_5\) 中 \(b-x\le6\Delta\) 且前四个靠 \(1/6\)；\(W_6\) 中后三与前三之差至多 \(6\Delta+O(1/L)\)，故全靠 \(1/6\)。复合 V 只多一或二真素；回写 \(6W_4+(36-6a_5)W_5+(150-6a_6)W_6\) 不重。W5 无第二条替换，第一条 V 必含真最大素，所以 \(a_5\le4\)；W6 任挑三星组至多 \(a_6\le\binom63=20\)。至少两块素窗宽 \(O(\Delta)\) 对长素 PNT、其余 Mertens，即真普通 \(\sum E\ll (X/L)\Delta^2\)，边界 \(1/L=o(\Delta)\)。

LD61 §2 的 Drappeau (2) 接各 \(E\)-原子的真实首/余素积，最小素轴 \(.164\le\log_X N\le .251\)，固定有限线性面的截点移动只影响跨格，不改原余量。该结论仅 \(r\) 外绝对与无权 q 内和（一个区间），**不是逐 q 绝对、更不能任添 q 的余商权**。主项去单位条件的共同素 \(>X^{.165}\) 足付；\(\tau_2(d)^B\) 从 unweighted (1) 用单模平凡界及 Cauchy 提升。于是 (1) 确实关于 \(F=P+E\)，不是关于 \(P\)。任何后续把 (3) 接到原 \(C^*(q)\) 并保同真轴、原粗门、\(o(H)\) 的论证尚另需完成，不能只由本附报新门值。
