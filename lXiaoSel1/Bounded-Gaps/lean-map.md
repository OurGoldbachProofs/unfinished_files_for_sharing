# 素数间隙 Lean 源码：可借用什么，不能跳过什么

本轮只读固定版本的源文件，逐处看声明、参数和调用语句。未编译、未跑内核、未用本地聊天、未给新命题建 Lean 项目。源码中的显式 axiom、带假设定理、作者报告与独立验证分开。

## OpenAI PrimeGaps186

固定 [61340d0b74163003b32756bb16e91d9209a5e330](https://github.com/openai/PrimeGaps186/tree/61340d0b74163003b32756bb16e91d9209a5e330)，文件 PrimeGaps186.lean，以下标识符均在 PrimeGap186 命名空间。

* [L147–165](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L147-L165)：显式 axiom **kloosterman3_bound**（任意素模非零参数，归一化三阶和 ≤3）、**kloosterman2_correlation_bound**（任意素模非零 A,B，去掉 0,−1 的移位二阶积和 ≤8p√p）。[L1055 起](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L1051-L1064)：显式 axiom **physical_integral_bounds**，具体积分收缩界，不是可随维度改变的任意参数定理。
* [L210530–540](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L210530-L210540)：**infinite_two_prime_translates_of_admissible_card_eq_40** 的证明体将上述三项直接传给 **exists_smooth_selberg_profiles_with_positive_first_moment**，不是仅靠 import 推测依赖。[L210612–635](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L210612-L210635)：**dhl_40_2** 由此转到整数的任意 40 元可容许集合；另一分支 **infinite_two_prime_translates_admissibleTuple** 代入特定 40 元组，再得 **primeGapLiminf_le_186**。不能删除三点后断言剩下 37 点必有两个命中。
* [L188007–029](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L188007-L188029)：**coherent_actual_residue_fullDiscrepancy_transfer**（有证明体）接受有限素数集 P、每素数 c 个非零剩余类、可变子集 U、P 支持的有限无平方模集、有限支撑复函数 u 和除数权次数 J。对每个模数选的一个可行实际剩余类给出所有全局选色的绝对误差平均，不要求该实际选择已全局一致。[L187940–974](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L187940-L187974) 的 **coherent_prime_color_fullDiscrepancy_transfer** 是其实际被调用的子工具，再调 **coherent_prime_color_crt** 与 [L187782](https://github.com/openai/PrimeGaps186/blob/61340d0b74163003b32756bb16e91d9209a5e330/PrimeGaps186.lean#L187782) 的 **coherent_color_fullDiscrepancy_transfer**。查该单文件只见 actual_residue 声明一次，不声称它是最终大定理调用的节点。
* 对 [trial37.md](trial37.md) 式 (6) 取 c=36，轮模 W 上选固定类，其余素数按 $h_i-h_j$ 选 36 色。可用来整理 CRT，成本 $36^{\omega(q)}$，或直接按每个 q 平均全部允许色。**它不提供任何新的解析消去**，尤其没有给式 (9) 的有号下界。

## AxiomMath PrimeGapsLib

固定 [1faa7b14e82ddebc2772dfb9153922f01b106477](https://github.com/AxiomMath/PrimeGapsLib/tree/1faa7b14e82ddebc2772dfb9153922f01b106477)。

* [PrimeGapsTheory/NumberTheory/Admissible.lean:103](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGapsTheory/NumberTheory/Admissible.lean#L99-L109) 的 **Finset.admissible_iff_le_card**：有限非负整数集合只需查不超过基数的各素模是否遗漏一类。适合验证 37 元组，不负责直径极小性或无穷命中。
* [PrimeGapsTheory/Endgame/ManyPrimes.lean:70–101](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGapsTheory/Endgame/ManyPrimes.lean#L70-L101)：**PrimeGaps.exists_prime_count_gt_of_S_pos** 对单个尺度要求该库定义的 S₂−ρS₁>0，**PrimeGaps.maynardTao_endgame** 调用它，但要求最终所有足够大尺度均有正差。我们的式 (9) 只有任意大好尺度，且轮模/权函数需另核，因此不能直接套后者。
* [同文件 L176–183](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGapsTheory/Endgame/ManyPrimes.lean#L176-L183) 的 **PrimeGaps.frequently_prime_gap_le_of_frequently_interval**：任意大起点的长度 L 闭区间含至少 r≥1 个素数，推出任意大序号 m 有 $p_{m+r-1}-p_m\le L$。取 r=2、L=168 就是我们需要的末步，独立于具体筛权。
* [PrimeGaps/Bounded246.lean:21–23](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGaps/Bounded246.lean#L21-L23) 的 **bombieriVinogradov_implies_frequently_prime_gap_le_246** 以 BombieriVinogradov 为参数，显式调用 **Gaps246.thm_main** 与 **PrimeGaps.existsEpsCert50**。[PrimeGapsTheory/Gap246/Endgame/Main.lean:39–100](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGapsTheory/Gap246/Endgame/Main.lean#L39-L100) 的 thm_main 调 **Gaps246.thm_dhl**（50 维、BV 和 50 维证书）及上条 frequently 末步。不能以换数组方式自动得到 37 维。

## 176 / 180

[Song–Yue v1 源包](https://arxiv.org/src/2612.03693v1) 不含 .lean，另查公开索引未定位配套 Lean；仅限此次检索，不表示作者一定没有。[Allahyar–Yianni v2](https://hexagonmath.org/2612.00427v2) 与 [Zenodo 24430219](https://zenodo.org/records/24430219) 是另一个 180 项目，论文列 A1–A4 和 N1–N14 条件接口。本轮只用其第 7 节双擦除容量公式作纸面成本测试，见 [endpoint-price.md](endpoint-price.md)。这些资源都没有直接支付新权的混合素数分布误差。
