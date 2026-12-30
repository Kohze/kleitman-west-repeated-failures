# Repeated failures of signed orders at positive density

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.2.0](https://github.com/Kohze/kleitman-west-repeated-failures/releases/tag/v1.2.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-repeated-failures/releases/download/v1.2.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.2.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.2.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density.bib) · [Download all files](https://github.com/Kohze/kleitman-west-repeated-failures/releases/download/v1.2.0/Repeated-Failures-of-Signed-Orders-at-Positive-Density-source.zip)

We determine the signed-order gap in the interior of fixed rows above dense binomial sizes. For each fixed rank r at least four, in any density interval strictly between one half and one, at least a constant times n^(r-4/3) sizes force a degree-preserving exchange of two members for two nonmembers in every optimum.

The asymptotic statements have no effective starting dimension here. The result counts failures of additive threshold representation. It gives no matching upper bound on their frequency.

## Changes in v1.2.0

Extends the obstruction from signed orders to arbitrary additive thresholds. In the strict comparison range every optimizer violates cancellation on two sets. The obstruction also propagates through optimal links. [Previous edition](https://github.com/Kohze/kleitman-west-repeated-failures/releases/tag/v1.1.0).

## Formal checks

The formal checks cover selected score identities, comparison inequalities and cancellation arithmetic. The counting, nesting and structural arguments remain on paper.

[RepeatedRows.lean](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.2.0/lean/RepeatedRows.lean) (17) · [Trades.lean](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.2.0/lean/Trades.lean) (5)

The [Lean log](https://github.com/Kohze/kleitman-west-repeated-failures/blob/v1.2.0/evidence/lean.txt) records 22 axiom reports, module source hashes and kernel replay. The main theorems rely on the written proofs.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The numerical checks use only the standard library.

```text
python -B checks/row_counts.py
python -B checks/growing_rows.py
```

The Python scripts count exterior edges by their lines, check the signed recursion and count wins by walking through row breakpoints. These finite checks test particular steps of the proof.

### New numerical checks

The additional check tests packing of single-exterior links, the finite trade obstruction and preservation under lifting. It does not reprove the asymptotic nesting results.

Run from the top of a fresh source copy. These programs use the Python standard library. The expected JSON results are in [evidence](https://github.com/Kohze/kleitman-west-repeated-failures/tree/v1.2.0/evidence).

```text
python -B checks/trades.py
```

### Kernel replay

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
