# Counting flats from four path lengths

Let $G$ consist of four internally disjoint paths between distinct terminals, each of positive integral length $m_i$. Length one contributes a direct edge. Several direct edges are distinct parallel edges. Write $s=\sum_i m_i$. The graphic matroid $M$ has the edges as elements and forests as independent sets. Its rank is $R=|V|-1=s-3$.

A flat contains every edge whose endpoints are already connected within it. Write $W_j$ for the number of rank-$j$ flats (Whitney numbers of the second kind). The dual $N=M^*$ is a parallel extension of the rank-three uniform matroid on four elements. Each path gives one class. A subset meeting $t$ classes has rank $\min(t,3)$ in $N$.

A cyclic set is a union of circuits, including the empty union. Equivalently no single deletion reduces its rank. Complements of flats in $M$ are exactly cyclic sets in $N$. Indeed the dual rank formula for $S=E\setminus F$ gives

$$
d=|S|-r_N(S)=R-r_M(F),\qquad h_d=W_{R-d}.
$$

Deleting an element of $S$ preserves dual rank exactly when adding that element increases the rank of $F$. Thus the sequence reverses, and the interior gap $\Delta_d=h_d^2-h_{d-1}h_{d+1}$ corresponds to rank $R-d$. Both endpoint counts are one. Papers may pad with zeros. The API checks only $1\le d<R$. For $(1,1,1,1)$ the sequence is $[1,1]$ and there are no interior tests.

## Computing the coefficients

Put $f_m=\sum_{j=2}^m\binom mj u^{j-1}$ and $Q_m=m+f_m$. With at most three occupied classes, cyclicity requires each occupied class to contribute at least two elements. With all four occupied, any nonempty choice per class works, and rank three gives one extra unit of nullity. Hence

$$
\sum_d h_du^d=\prod_i(1+f_{m_i})-\prod_i f_{m_i}+u\prod_i Q_{m_i}.
$$

The subtraction excludes four occupied classes from the first case. Truncation after degree three suffices for $\Delta_2$. The implementation uses the factorization from Study III. The independent test constructs the graph and checks every edge subset for closure.

## Three scopes

* **I** uses synchronized coefficient sequences and convolution. The [formal classification](https://github.com/AlanAkillove/theta-nnn-one-lean/tree/c475476fc28828ea94e95ca119b0a0d123e118e8) is `ThetaNNNOne.DualModel.graphicTheta_logConcavity_classification`. The model defines the graphic object via duality and supplies a connectivity bridge. [Ashfaque](https://www.researchgate.net/publication/408468982) also discusses the threshold 26.
* **II** uses ratio dominance and a central descent within blocks. Its draft gives $144\Delta_2=\Phi(a,b,c)$ when $m_4=1$. Substituting $a=b=c=n$ gives $9n^2(n-1)(-2n^6+54n^5-84n^4+49n^3-14n^2-n+2)$. The sign analysis and the off-two result together recover I.
* **III** groups ordered pairs of cyclic sets by their labelled union. The [draft](https://github.com/AlanAkillove/theta-u34/blob/main/paper/Central.pdf) gives a symmetric-chain proof that only unions with class sizes $1,3,3,3$ up to order contribute a negative local difference, at corank two. The global sign there requires a separate calculation. In the coefficient model, [Paired.short_class_gap](https://github.com/AlanAkillove/theta-u34/blob/main/formalization/Layers.lean) proves the off-two inequalities whenever at least one class has size at most one. For arbitrary sizes the remaining construction concerns unions with at least two labels in every class.

These implications describe the statements. The three proofs have different routes. The Lean developments for I and III are separate projects. Study II has executable checks and no corresponding full Lean development.

## Further reading

[Larson](https://arxiv.org/abs/2607.02208) gives the original 79-edge example. [Divoux et al.](https://arxiv.org/abs/2608.07342) use theta graphs, direct sums and lifts to obtain many peaks. [Dong, Liu and Mao](https://arxiv.org/abs/2610.29893v2) treat a weighted flat inequality with applications including Whitney numbers of the **first** kind.
