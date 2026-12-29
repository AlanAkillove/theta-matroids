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

## Comparing pairs without changing the union

For a fixed labelled union with class sizes $t$, let $U_t(y,z)$ give
each ordered cyclic pair $(X,Y)$ the weight $y^{\nu(X)}z^{\nu(Y)}$,
where $\nu$ denotes nullity. Put $H(u)=\sum h_du^d$. Grouping by the
union gives

$$
H(y)H(z)=\sum_{t\le m}\left(\prod_i\binom{m_i}{t_i}\right)U_t(y,z).
$$

In degree $2k$ we want the coefficient at $(k,k)$ minus the one at
$(k-1,k+1)$. A symmetric chain $C_r=y^r+y^{r-1}z+\cdots+z^r$,
shifted by a power of $yz$, contributes zero to this difference unless
$r=0$, when it contributes one. Joining two chains preserves positivity.

$$
C_r C_s=\sum_{j=0}^{\min(r,s)}(yz)^j C_{r+s-2j}.
$$

This identity is the reason to use chains. The cyclicity condition
can remove endpoints, so the identity alone does not finish the proof.
[Pages 3–6](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf#page=3) show how neighboring
chains supply the missing central terms, including when all four
classes have at least two labels.

The only negative local difference occurs at $k=2$ for a permutation
of $(1,3,3,3)$. Total nullity four and ranks at most three leave room
for at most ten labels with multiplicity. A union of ten forces disjoint
sets of rank three. The set containing the singleton must occupy all
four classes. Its partner needs at least two labels in each triple.
Hence $3^3$ choices give $(1,3)$, and none give $(2,2)$.

For one direct edge this yields the [identity](https://github.com/AlanAkillove/theta-u34/blob/main/formalization/Obstruction.lean)

$$
\Delta_2(a,b,c,1)=B(a,b,c)-27\binom a3\binom b3\binom c3,\qquad B(a,b,c)\ge0,
$$

where $B$ sums the contributions of all other unions. In particular,
if any of the three lengths is at most two, every inequality holds.

## Why 26?

For $(n,n,n,1)$ the three coefficients give

$$
16\Delta_2=n^2(n-1)\left(2n^4Q(n)+49n^3-14n^2-n+2\right).
$$

Both intervals follow from the same quadratic.

$$
Q(n)=8+(n-2)(25-n)=-16-(n-26)(n-1).
$$

For $2\le n\le25$ the first expression is at least eight and the
remaining cubic is positive. From 26 onward the second expression is
at most $-16$, so $2nQ(n)+49<0$ and $-14n^2-n+2<0$. At one the rank is
one. This gives the [threshold](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf#page=2) for all positive integers.

## Examples and attribution

![Small four-path graph beside the signed gaps for three larger graphs](assets/theta.svg)

| Path lengths | Edges | Gap at corank two | Failed interior coranks |
|---|---:|---:|---|
| (25, 25, 25, 1) | 76 | 6,568,923,750 | none |
| (26, 26, 26, 1) | 79 | −14,546,142,650 | 2 |
| (25, 26, 26, 1) | 78 | −5,518,248,125 | 2 |

See [Larson](https://arxiv.org/abs/2607.02208) for the 79-edge example
and [Divoux, Larson, Lowen and Wang, Example 2.2](https://arxiv.org/pdf/2608.07342#page=5)
for the 78-edge example. [Ashfaque](https://www.researchgate.net/publication/408468982)
also discusses the threshold 26. These examples make no minimality claim.

~~~python
from theta_matroids import ThetaMatroid

m = ThetaMatroid(25, 26, 26, 1)
assert m.cyclic_counts(max_defect=3) == [1, 17850, 933425, 49120475]
assert m.whitney_numbers()[72:75] == [49120475, 933425, 17850]
assert m.log_concavity_difference(2) == -5518248125
~~~
