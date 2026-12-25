# Whitney numbers of generalized theta graphs

How much can one extra edge change? Join two vertices by four internally disjoint paths. Give three paths length 25 and the fourth length one. The flat counts of the graphic matroid are log-concave. Lengthen each long path by one edge and exactly one inequality fails.

![A four-path graph and signed gaps for three examples](assets/theta.svg)

The drawing shows a small graph so every edge is visible. The bars use the three larger graphs below. A negative gap means that the middle count squared falls below the product of its neighbors.

## Reproduce the transition

Run at the repository root with Python 3.10 or later. All computations use integers. Only the displayed bar labels are rounded.

```sh
python theta_matroids.py
python -m unittest -v
python figure.py
```

| Path lengths | Edges | Gap at defect 2 | Failed interior indices |
|---|---:|---:|---|
| (25, 25, 25, 1) | 76 | 6,568,923,750 | none |
| (26, 26, 26, 1) | 79 | −14,546,142,650 | 2 |
| (25, 26, 26, 1) | 78 | −5,518,248,125 | 2 |

The last row reproduces [Divoux, Larson, Lowen and Wang, Example 2.2](https://arxiv.org/pdf/2608.07342#page=5). It saves one edge relative to [Larson's example](https://arxiv.org/abs/2607.02208). Minimality remains outside the scope of this calculation.

```python
from theta_matroids import ThetaMatroid

m = ThetaMatroid(25, 26, 26, 1)
assert m.cyclic_counts(max_defect=3) == [1, 17850, 933425, 49120475]
assert m.whitney_numbers()[72:75] == [49120475, 933425, 17850]
assert m.log_concavity_difference(2) == -5518248125
```

## What the three studies establish or ask

| Study | Scope | Evidence |
|---|---|---|
| [I · Three equal long paths](https://github.com/AlanAkillove/theta-nnn-one-lean) | For positive $n$, failure occurs exactly at $d=2$ and $n\ge26$. | Lean 4 project with finite `native_decide` checks |
| [II · Three arbitrary paths](https://github.com/AlanAkillove/theta-abc-one) | With one path of length one, a degree-nine polynomial determines the exceptional sign. | Research manuscript and algebraic checks |
| [III · Four arbitrary paths](https://github.com/AlanAkillove/theta-u34) | The draft confines failures to corank two. | [Research draft 1.0 (PDF)](https://github.com/AlanAkillove/theta-u34/blob/main/paper/Central.pdf) and partial Lean proof |

[Definitions, derivation, proof dependencies and limitations](MATHEMATICS.md) explain the direction of the sequence. The tests independently enumerate graph flats for the 15 sorted tuples with lengths up to three and check the proposed restriction on failures for 330 sorted tuples with lengths up to eight. Finite tests cannot establish the general statement.

[Tested revisions and CI results](CHECKPOINTS.md) · [Research and maintenance plan](ROADMAP.md)

## Research questions

Which four-tuples have negative gap at defect two? Can one certify a minimum size within this family? How can the chain allocations be constructed directly from labelled pairs in Lean?

## Attribution and reuse

Cite the original examples linked above. For computations, record the repository revision, input tuple and Python version. For the formal classification use the citation metadata of the linked Lean project. This release contains computational examples and study notes. Manuscripts remain under review. Study I builds on GitHub and prints the dependencies of both final theorems. See [checkpoint 02](CHECKPOINTS.md) for the native computation assumptions.

AI tools assisted proof exploration, algebra checks and exposition in Study I. AI also assisted the preparation of these scripts and documentation.
