# Log-concavity on four paths

[中文导读](README.zh-CN.md) · [Seven-page paper](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf) · [Lean proof guide](https://github.com/AlanAkillove/theta-u34/blob/main/PROOF.md) · [Definitions and counting](MATHEMATICS.md)

Join two vertices by four internally disjoint paths of positive lengths.
If the lengths are $(25,25,25,1)$, the flat counts are log-concave.
With $(26,26,26,1)$ exactly one inequality fails. Why just one?

**For every four-path graph, only corank two can fail.** Write $h_k$ for
the number of flats of corank $k$ in its graphic matroid, using zero beyond
the rank. These are the Whitney numbers of the second kind in reverse order.
One comparison settles ordinary log-concavity of the entire sequence.

$$
h_2^2\ \ge\ h_1h_3
$$

## The one union that loses

Take complements of two flats and fix their union, keeping the edges
labelled. In the dual matroid the complements are cyclic sets. Their
nullities are the original coranks. Compare pairs of nullities $(k,k)$
with pairs of nullities $(k-1,k+1)$ inside this union.

![One choice from each triple gives 27 unbalanced pairs and no balanced pairs](assets/obstruction.svg)

The picture shows one of the 27 choices. Each triple lets the green set
choose one edge. The orange set must take the other two.
The proof uses symmetric chains to show that **every other union shape
contributes nonnegatively**. Other unions can cover the loss, so the
picture alone cannot decide the global sign.

## Three ways into the same proof

| Start with | Question | Read |
|---|---|---|
| [I · Equal paths](https://github.com/AlanAkillove/theta-nnn-one-lean) | Why does $(n,n,n,1)$ first fail at 26? | [Two bounds on one quadratic](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf#page=2) |
| [II · A direct edge](https://github.com/AlanAkillove/theta-abc-one) | How often does this loss occur in $(a,b,c,1)$? | [The counting argument](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf) |
| [III · Four paths](https://github.com/AlanAkillove/theta-u34) | Why is there no other loss for arbitrary lengths? | [The full proof](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf) |

## Check an example

~~~sh
python theta_matroids.py 25 26 26 1
~~~

The first three counts are 17,850, 933,425 and 49,120,475.
The difference is **−5,518,248,125**. The calculator uses exact integers
and stops after degree three. [Derivation and original examples](MATHEMATICS.md).

[Verified revisions](CHECKPOINTS.md) · [Guide for maintainers](ROADMAP.md).
The shared Lean proof works for arbitrary lengths. Bounded tests and the
earlier Mathlib proof with native certificates are separate.

Jianqiu Zheng · School of Mathematics and Big Data, Chongqing University of Education, Chongqing, China.
These research drafts have not been peer reviewed. OpenAI's GPT series assisted with
proof development, formalization, verification and writing.
