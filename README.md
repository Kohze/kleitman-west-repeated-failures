# Repeated failures of signed orders at positive density

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-repeated-failures/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-repeated-failures/releases/download/v1.1.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.1.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.1.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.bib) · [Download all files](https://github.com/Kohze/kleitman-west-repeated-failures/releases/download/v1.1.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density-source.zip)

For each fixed rank at least four, in the interior of every fixed row q ≥ 2 above a dense binomial size, we determine the exact gap between the unrestricted and signed optima. The limiting proportion of failures within that row is (q−1)/(2q). Counting an explicit construction across growing rows gives at least a constant times n to the power 8/3 failing sizes in every fixed density interval strictly between one half and one.

The proof uses the companion preprint Exact recursion at positive density in the Kleitman-West problem. The unrestricted formula assumes at least q+1 exterior letters and a fixed density gap. The growing-row comparison supplies a lower bound.

## Changes in v1.1.0

Specifies when the initial approximation at limiting density one half is available in a chosen orientation. [Previous edition](https://github.com/Kohze/kleitman-west-repeated-failures/releases/tag/v1.0.0).

## Formal checks

The checks cover the row arithmetic, transition coefficients and trimming margins. The proofs of concentration, selection and the limiting count remain written mathematics.

[RepeatedRows.lean](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.1.0/lean/RepeatedRows.lean) (17)

The [Lean log](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.1.0/evidence/lean.txt) records 17 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The numerical checks use only the standard library.

```text
python -B checks/row_counts.py
python -B checks/growing_rows.py
```

The Python scripts count exterior edges by their lines, check the signed recursion and count wins by walking through row breakpoints. These finite checks test particular steps of the proof.

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Build the paper

Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error Repeated-Failures-of-Signed-Orders-at-Positive-Density.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
