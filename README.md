# Finite levels of the generalized 3-adic exceptional set: exact dimensions and forbidden distances

**Timofei Iuzhakov** · Research preprint · Version 1.0.0 · 19 December 2026

[Read the paper (PDF)](https://ppadfoot.github.io/3-adic-cantor-levels/3-adic-cantor-levels.pdf) · [DOI 10.5281/zenodo.25431831](https://doi.org/10.5281/zenodo.25431831) · [Article page](https://ppadfoot.github.io/3-adic-cantor-levels/) · [Release](https://github.com/ppadfoot/3-adic-cantor-levels/releases/tag/v1.0.0) · [Source and checks](https://ppadfoot.github.io/3-adic-cantor-levels/3-adic-cantor-levels-sources.zip)

## How large is a finite level?

Let $\Sigma$ consist of 3-adic integers whose ternary digits are 0 and 1. The level $V_J$ contains the points $x$ for which $J$ distinct positive integer multipliers, including 1 and all congruent to 1 modulo 3, satisfy $M_i x\in\Sigma$.

**Theorem 1.1** gives the exact answer for every $J\ge 2$.

$$
\dim_{\mathrm H} V_J=\dim_{\mathrm P} V_J=\log_3 x_J,\qquad x_J^2=2+x_J^{3-2J},\qquad x_J>\sqrt{2}.
$$

![Hausdorff and packing dimension of the finite levels from J = 2 to J = 11](levels.svg)

The excess above $\tfrac12\log_3 2$ is asymptotic to $2^{-J-1/2}/\log 3$. The [earlier result in Section 15](https://github.com/ppadfoot/lagarias-zero-dimension/blob/v4.0.0/paper/generalized_exceptional.tex) determines the limit and the infinite-visit dimension. The finite-level formula also describes the largest Assouad dimension of a fixed intersection. The level numbering counts 1 as the first multiplier. See [Abram and Lagarias, pp. 355–356](https://doi.org/10.4171/JFG/11) for the generalized nesting constant.

| J | Dimension (rounded) | One maximizing tuple |
| --- | --- | --- |
| 2 | 0.43801788 | 1, 4 |
| 3 | 0.37685063 | 1, 4, 28 |
| 4 | 0.34793447 | 1, 4, 28, 244 |
| 5 | 0.33274362 | 1, 4, 28, 244, 2188 |

The extremizers here allow general integer multipliers. The Erdős problem on ternary powers of two remains open.

## Related results

- **Integer distance graphs, Theorem 1.2.** At every positive activity the hard-core pressure for $k$ forbidden distances is largest for the first $k$ odd numbers and smallest for the first $k$ positive integers, up to dilation. Both classifications have uniform strict gaps at fixed size and activity.
- **Affine prefix counts, Theorem 4.1.** A bound uniform in the additive shifts controls the number of admissible prefixes. Section 5 deals with distinct splits of the multiplier tree that occur at the same digit position.
- **Extremal structure, Corollary 6.1.** For $J\ge5$ a maximizing tuple must have a comb-shaped prefix tree with an odd progression of splitting depths up to dilation.
- **Sum-free triplets, Theorem 7.1.** For every fixed $m\ge2$ the leading count of ordered triples of subsets of a prime cyclic group with $(A+B)\cap C=\varnothing$ and minimum size $m$ is $\tfrac32 p(p-1)\lambda_m^p$, where $(\lambda_m-2)^2\lambda_m^{m-1}=1$ and $\lambda_m>2$. The same estimate holds for minimum at least $m$. See [Araujo, Balogh and Garcia](https://doi.org/10.37236/10170) for the earlier small minima.

## Reproduce the checks

Use Python 3.10 or later with the standard library. Run from the repository root or the extracted source directory.

```sh
python3 -B run_checks.py
```

[Expected output](verification.txt) · [LaTeX source](cantor_levels.tex) · [Release checksums](https://ppadfoot.github.io/3-adic-cantor-levels/SHA256SUMS)

| File | Scope |
| --- | --- |
| [prefixes.py](checks/prefixes.py) | Affine systems, odd progressions and complete binary trees |
| [distances.py](checks/distances.py) | Weighted independent sets, both extremal recurrences and strict one-step deficits |
| [tree_weights.py](checks/tree_weights.py) | Internal weights, rational inequalities and root brackets in Section 5 |
| [triplets.py](checks/triplets.py) | Cyclic link graphs, transfer matrix traces and ties for the smallest set |

The finite tests supplement the proofs. The arguments have not been formally verified in a proof assistant.

Build the PDF by running `pdflatex -jobname=3-adic-cantor-levels cantor_levels.tex` twice with a standard TeX Live installation. The manifest inside the ZIP covers its extracted contents. The repository manifest covers the four downloadable release files.

## Citation

[Zenodo and BibTeX](https://ppadfoot.github.io/3-adic-cantor-levels/#cite) · [CITATION.cff](CITATION.cff) · [CITATION.bib](CITATION.bib)

```bibtex
@unpublished{iuzhakov2026cantorlevels,
  author  = {Iuzhakov, Timofei},
  title   = {Finite levels of the generalized {3-adic} exceptional set: exact dimensions and forbidden distances},
  year    = {2026},
  month   = dec,
  note    = {Preprint, version 1.0.0, 19 December 2026},
  doi     = {10.5281/zenodo.25431831},
  url     = {https://ppadfoot.github.io/3-adic-cantor-levels/},
  keywords = {3-adic Cantor set, generalized nesting constant, Hausdorff dimension, distance graphs, sum-free triplets}
}
```

[Research website](https://ppadfoot.github.io/) · [Contact](mailto:yuzhakovtimofei@gmail.com) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

OpenAI ChatGPT and Codex assisted with mathematical exploration, the preparation of proofs and text, verification software and internal review.

## Аннотация

Найдены точные хаусдорфова и упаковочная размерности каждого конечного уровня обобщённого 3-адического исключительного множества. Для графов на целых числах с заданным числом запрещённых расстояний определены оба экстремальных темпа роста и все случаи равенства. Получена асимптотика числа троек множеств без решений уравнения a + b = c по простому модулю при фиксированном размере наименьшего множества.
