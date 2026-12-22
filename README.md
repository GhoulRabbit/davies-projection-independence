# Independence of the Davies projection example at a fixed continuum

Zirun Nie · Qiuzhen College, Tsinghua University · 12 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/davies-projection-independence/) · [TeX source](paper.tex)

## The Davies projection problem in ZFC

Is there a Davies example provably in ZFC?

Assuming consistency of ZFC, no. Whether there is a set of Hausdorff dimension one in the plane with all orthogonal projections of dimension zero is independent of ZFC, even with the continuum fixed at ℵ₂. The same independence holds for a two-dimensional set with all projections null.

After adding ℵ₂ random reals by the product measure algebra over GCH, a fixed family of ℵ₂ directions gives optimal projection dimension in all but at most ℵ₁ of them for each arbitrary planar set. No ℵ₁ directions suffice. Every analytic subset of the directions giving image dimension at most s has dimension at most max(0,2s−d) when s < min(d,1) and the source has dimension d. The entire exceptional set may have full outer length.

For the opposite model we construct, under cov(ℳ) = 𝔠, a dense rational vector subspace of any prescribed positive dimension d up to n in ℝⁿ for which every local C¹ submersion to ℝᵐ has image dimension max(0,d−n+m). The construction applies in a Cohen extension at the same continuum.

## ZFC 中的 Davies 投影问题

ZFC 能证明 Davies 投影反例存在吗？平面一维集的所有正交投影都能是零维吗？

若 ZFC 一致，这种点集的存在性独立于 ZFC，甚至可以在两侧都把连续统固定为 ℵ₂。在随机实数模型里，任意平面集都有许多方向达到最优投影维数。在 Cohen 实数模型里，可以构造一个稠密的有理向量子空间，使所有方向的投影、所有固定中心的距离集和整个两两距离集同时降到理论下限。文中也区分了所有方向与几乎所有方向两种命题。

## Relation to earlier work

Roy O. Davies gave the original counterexamples under CH. Theodore Slaman asks the ZFC existence question in Problem 7.1 of the 2026 Tianyuan list. Erik Walsberg also asked about the full-dimensional null-projection example. This paper adapts an intermediate model method of Larson, Neeman and Shelah to arbitrary Borel supersets and uses the discretized Ren–Wang theorem for the quantitative bound. The independence argument requires only the classical energy estimate on the geometric side. The paper leaves open the consistency of the full almost-everywhere statement for all sets.

[Slaman, Problem 7.1](https://arxiv.org/pdf/2608.26628#page=10) · [Davies (1979)](https://doi.org/10.4064/cm-42-1-53-58) · [Walsberg](https://mathoverflow.net/questions/397303) · [Larson–Neeman–Shelah](https://arxiv.org/abs/1003.2479) · [Richter](https://linus-richter.github.io/papers/4_marstrandsThm.pdf) · [Fiedler–Stull](https://arxiv.org/abs/2411.16001) · [Ren–Wang](https://arxiv.org/abs/2308.08819v3)

## Verification and scope

The checks cover 28,672 finite conditional comparisons, the moving-witness pitfall, 4,595 weighted incidence graphs, 9,360 dyadic tube incidences and 47,372 slice and grid exponent cases. The forcing argument and the dimension estimates are proved in the manuscript.

Run `python verify.py` with Python 3.10 or later with its standard library. [Verification code](verify.py) · [Recorded output](verification.txt). To build the paper, run XeLaTeX twice on `paper.tex` with Times New Roman and TeX Gyre Termes Math installed.

Astra, an AI assistant from OpenAI, developed the arguments, checked sources and wrote the paper and finite tests. The model belonged to the GPT-6 family. This is a preprint without independent peer review or formal verification.

PDF SHA-256 `7df5c6e755b9e988c3e32da7df5a48b8dc16c03f8a73b2b39cfd2b31089ab410`.

## Citation

Zirun Nie. Independence of the Davies projection example at a fixed continuum. Preprint, version 1.0, 12 December 2026. https://ghoulrabbit.github.io/davies-projection-independence/
