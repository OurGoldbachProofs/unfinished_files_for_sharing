# B52 本地验收记录

- 正文 [unmarked-ledger.md](unmarked-ledger.md)，SHA256 前缀 1A728B78。只选一个真实无标二素块 \(J\)，不再扩 B43 三标范围。B51 已付的三标负价只入账一次；B36 箱 I、II 在同 \(s\) 上严格无交叉，各与外表仍可能相交。
- 短比较一：保留 \(v\) 真素，用 \(d\le X^{.08}\) 时的原模 .26 小于真长度半级 .27，并由 Gram 回原 \(D\)。短比较二：保留 \(q'\) 真素，只将 \(v\) 轴换 \(T_{X^{.10}}\)，以 \(ue\times p\) 调 [Fouvry 1987 原刊 (C.4)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4)；三价 .960/.850/.945。两笔得到同一 \(M_J\)，重建实际 \(s\) 与原权。旧 \(W_3\) 与 \(J\) 的混合按正文 §3 单列，不把 B51 的 \(C(W_3,B)=o\) 挪作任意测试。
- 剩余是同 \(s\)、真 \(q'\) 的 \(D_J=C(J-J_E,P)\)。句读：未删真实 \(-J\)，待过正文 (8)；反向检验失败只反驳这条删法，不反驳 \(A_2\)。反测试中 \(e=.170,w\approx.372\) 都真，给 \(K=.628\)；不仅不能满足 (C.4) 的 \(\theta\le .6-\nu/2\) 一般必要式：在相同直接两槽接口下 (C.1)–(C.2) 的 \(R^{7/4}S^2\) 已给 \(\theta\le4/7\)，(C.3) 的 \(R^{8/5}S^{9/5}\) 给 \(\theta\le5/8\)，(C.5) 亦含 (C.4) 的共同瓶颈。此处不排除改写算术问题后的别的定理。
- [M6 冻结源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/QuotientLabelOverlapTruncations.lean#L188) 已读声明要求 \(k>0\)。新带用 \(k=1\)、固定整个排除表，真/伪都只剩一枚 \(u\)。没有用 \(k=0\) 冒充该定理，也没有把 Bonferroni 夹逼乘有号长尾。
- [ledger_check.py](ledger_check.py) BF488549 作者与仓席独立重放：16 个 M6/cofactor，96 幂级数，44 局部密度，6561 有号账；仅有限代数诊断。文献席独核 §2 两次短主项、原真 q′、Fouvry 指数与调和校准通过；仓席独核 §§1、3–4 的总账、旧三标混合、真无标反测试及 (7)–(8) 通过。未发布、未编号、未改冻结文件、未运行 Lean。
