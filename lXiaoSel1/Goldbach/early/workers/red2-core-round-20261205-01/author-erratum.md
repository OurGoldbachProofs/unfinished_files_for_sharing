# Author erratum: first marked moment

For §3 of `author-math.md` and the `marked_dyadic_limsup` field in `author-result.json`, use **<0.095** as the bound obtained from Wu's elementary upper estimate. In particular the limsup is <0.10. This additive correction preserves both frozen files.

Indeed the proved upper expression is 3−(3 log 4+4)/(5ω(5)). [Wu, Lemma 2.10](https://www.impan.pl/shop/publication/transaction/download/product/82961), gives ω(5)≤0.561522. With the rational logarithm enclosure used in the batch this bounds the expression above by 0.09401366844, which is <0.095. This calculation cannot justify <0.094. The contradiction to the proposed all-N premise V≥M follows with the corrected constant.

For clarity, the earlier local dyadic computation supplies a separate, sharper input: log 2/(5ω(5))≥0.2469112. It gives 3−(6+4/log 2)·0.2469112 <0.09367. For instance, using log 2<0.693148 suffices for this final comparison. This refinement uses the [earlier certified Buchstab computation, §2.1](../../tasks/red2-six-numbered-problems.zh.md); the coarse reading above needs only Wu's bound. The machine-readable diagnostic and the batch summary should use the coarse <0.095.
