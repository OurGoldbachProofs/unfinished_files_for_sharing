# B50 本地验收记录

- 正文 [uniform-left.md](uniform-left.md)，SHA256 前缀 EE67E1B0。[B49](../batch49/fouvry-left.zh.md) 与 [B48](../batch48/minimum.zh.md) 冻结，不改原文件。
- 刊本已实读 [Fouvry–Radziwiłł 2022, pp. 538–539](https://smf.emath.fr/sites/default/files/2023-04/ens_ann-sc_55_537-568__sample.pdf#page=5)，Definition 1 与 Cor. 1.1(ii) 刊本式 (3)，[预印本](https://arxiv.org/html/1811.08672v1) 式 (4)。即使 \(3\mid e\) 也只取固定左余类 \(2\bmod K\)，不套任意右类定理。不使用 Fouvry 更宽矩形版本。
- 关键面积不等式有裕：\(\varepsilon=.001\) 时短腿最高 .016，余 .060777…；实际模最多 \(3X^{.502}\)，指数余 .00176190…；近星端误幂至多 1.510。即使任固定 \(\theta<53/105\)，\(\ell=r\) 本原独腿总误因子仍低于 \(X^{.985+o(1)}\)。
- [uniform_check.py](uniform_check.py)，SHA256 前缀 AAFE3A57，作者真实重放：400 CRT（206 相容、194 不相容、50 相容升次、65 相容含 3），58 小类；另核有理指数。仅检查归一、CRT 和门槛，不是素数渐近证据。仓席独立重放同值。
- 仓席独立纸核 §§2–3 通过（B49、B48 为输入）：含 3 固定左类、\(\ell=r\) 本原校正、\(k=\ell h\)、端点与双方 BV/SW 小素还原均合。文献席独立纸核 §§1、3 通过：原右 \(m\) 的 mod-3 单位、\(r'^2\) 升次、一次 \(1/2\) 对消和原权保留均合。
- 付款是原 B43 真 \(p'q'\)、同一个 \(s\)、原 \(s\kappa_f\)、原逐 \(q'\) 积分上的 \(O_A(X^2L^{-A})=o(H^2)\)。两边小素校准主系数相同。仅 \(M\le X^{.502}\) 或正文所列固定指数；未证余段或 B43 (8)。不发题、无新增公开 ID、不跑 Lean。
