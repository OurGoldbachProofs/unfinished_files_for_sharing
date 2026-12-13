# R64｜如果允许随意伪造两个独立边缘，最像真实配对的是什么？

[R63](../../round63/lead/overview.zh.md) 的假配对，要求两张表各自的分布仍然正确。现在取消这一限制，让对方任意选择两个独立的分布，甚至可以随 X 改变。记 \(L=\log X\)，在允许的区间和等差类中均匀抽真素数 p，\(p-h=BCT\)，切点 \(\exp(L^\alpha),\exp(L^\theta)\)，\(0<\alpha<\theta<1\)。则
\[
  \sup_{Q_1,Q_2}\{1-\mathrm{TV}(\mathcal L(C,T),Q_1\otimes Q_2)\}
   \sim L^{-(\theta-\alpha)/2}.
\]
完整整数记录成立；仅把 \(\log C/L^\alpha,\log(X/T)/L^\alpha\) 按任意趋零的共同网宽取整，也有相同首项。最优的独立伪造能比保留真边缘时更常混淆，但这种可能性仍然趋于零。一个达到首项的构造把两张表各自限制到归一化对数位于 \([0,e^\gamma L^{(\theta-\alpha)/2}]\)，在各自允许的整数中独立按倒数抽样。这不是一个对所有未知伪造分布通用的检验器。

- [independent.md](independent.md)，9A2A4494。上界只用小素因子联合律和实分析不等式；完整整数配对的下界仍使用 R61–63 对 [Hughes v1 定理 12、36 原述](https://arxiv.org/html/2612.15815v1#S10) 的推导。
- [kernel.md](kernel.md)，3AD2D9A7。独立的 Dickman 核最优常数不等式。末步所用有理数证书由 [kernel_check.py](kernel_check.py)（26DEBA3B）逐项重放。

两稿各经三席非作者内部纸审。未作外部审稿、形式化或优先权认定。这里问的是两张因子表是否来自同一个移位样本，不能由此推得 \(p-2\) 也是真素数。
