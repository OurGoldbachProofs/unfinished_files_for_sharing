# 孪生素数 · 固定差 2

[返回总览](../README.md) · [逐轮索引](ROUNDS.md) · [工作日志](status.md) · [按目录查全部文件](CATALOGUE.md)

目标是证明有无穷多个素数 $p$ 使 $p+2$ 也是素数。允许两个素数之差在一组数值中变动，会得到另一个问题，见[有界素数间隔](../Bounded-Gaps/README.md)。

## 从最后一次复核读起

1. [第 83 轮](round83/lead/README.zh.md)固定筛权和余项。第 84 轮依次处理[覆盖门槛](round84/lead/threshold.md)、[局部商空间](round84/lead/quotients.md)和[联合计数](round84/lead/joint.md)。
2. [第 84 轮复核](round84/repository/joint-review.md)保留了上游纸面估计和网格输入。把区间内的孪生素数对数按文中的主项归一化为 $B$，把同一权重留下的有号余项记作 $R$。稿件得到 $\liminf(R+1.5B)>0.7143990529$。若另证 $\liminf R\leq 0.71439$，就能沿无穷多个尺度逼出正的 $B$。**仍欠这一条关于真实素数的余项估计。**
3. 第 85 轮另有[相位整理](round85/lead/phases.md)与[上筛改进稿](round85/lead/upper.md)。后者尝试把上述充分门槛放宽到 0.71457。两份均按待核稿收录，没有据此宣布得到真实的余项上界。

## 其他入口

- [傅里叶方法](route-fourier/README.md)与[第 74 轮提出的具体问题](round74/lead/expert-question.zh.md)。
- [按时间看 85 轮和 27 批社区题稿](ROUNDS.md)。每轮保留当时的尝试、局部验证和纠错，不能把轮次当成证明进度。
- [复算记录](../REPLAYS.md)列出分享版实际跑过的检查。第 72、74 轮的两份网格源以文本保留，供第 84 轮的脚本读取。
