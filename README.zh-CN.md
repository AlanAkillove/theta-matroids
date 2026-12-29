# 四条路径上的对数凹性

[English](README.md) · [七页主稿](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf) · [两页特例](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf) · [Lean 证明索引](https://github.com/AlanAkillove/theta-u34/blob/main/PROOF.md)

在两个顶点之间连四条内部互不相交的路径。三条长路各有 25 条边，再加一条直边，图拟阵各秩的平坦集数满足对数凹性。把三条长路各延长一条边，恰好有一处不等式失效。为什么只坏一处？

**对于任意四个正整数路径长度，只有余秩 2 可能失效。** 设图拟阵的秩为 $R$，令 $h_k=W_{R-k}$ 表示余秩为 $k$ 的平坦集数，也就是倒序排列的第二类 Whitney 数。超出秩的项补零。整列是否满足普通对数凹性，只需看

$$
h_2^2\ \ge\ h_1h_3.
$$

## 从图上看出 27

给每条边一个不同的标号。取两个平坦集的补集 $X,Y$，先固定它们的并集。在对偶拟阵中，这两个补集都是循环集，零度（元素数减秩）正好等于原平坦集的余秩。于是 $h_k^2-h_{k-1}h_{k+1}$ 比较的是两种有序对的数量。固定并集以后，就可以只看其中的边能怎样分配。

![绿色取直边和每组三条边中的一条，橙色取余下的边](assets/obstruction.svg)

图中固定了十条边，四条路径上分别有 $3,3,1,3$ 条。若两个零度之和为 4，由于两边的秩至多都是 3，它们必须互不相交，且各自的秩都为 3。

拿到单边的那一方必须碰到全部四组。另一方要达到秩 3，就得碰到余下三组，而且每组至少拿两条，否则删去某一条边就会降秩。于是每组三条边恰好分成一条和两条。

- 零度为 $(1,3)$ 的有序对有 $3^3=27$ 个，图中画出其中一个。
- 零度为 $(2,2)$ 的有序对一个也没有。

**难点在于证明其余并集都不会亏。** 主稿用对称链把同一总次数下的分配按离中心的距离排起来，比较中心项和相邻项。只有上图这一种形状（允许交换四条路径的位置）在余秩 2 贡献 $-27$。其余并集的正贡献仍可能补足这笔差额，所以出现这种形状并不意味着整张图一定失效。

## 按问题选读

| 想弄清的事 | 仓库 | 从哪里读起 |
|---|---|---|
| 三条等长路径为何从 26 开始失效？ | [第一篇](https://github.com/AlanAkillove/theta-nnn-one-lean) | [第 2 页](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf#page=2)用同一二次式的两种写法处理整个范围 |
| 三条路径不等长时，负贡献出现几次？ | [第二篇](https://github.com/AlanAkillove/theta-abc-one) | [第 1 页](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf)从每条长路各选三条边 |
| 去掉直边条件，为什么仍然只有这一种例外？ | [第三篇](https://github.com/AlanAkillove/theta-u34) | [七页主稿](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf)第 2–6 页证明局部比较，第 7 页判定总差额 |

主结论的范围是四路径图的**普通对数凹性**。超对数凹性需要另行处理归一化因子。

## 验算一个例子

~~~sh
python theta_matroids.py 25 26 26 1
~~~

程序只算到三次项，得到 $h_1=17850$、$h_2=933425$、$h_3=49120475$，所以差额为 $-5518248125$。可对照[计数推导与例子出处](MATHEMATICS.md)。

[版本与验证记录](CHECKPOINTS.md)区分主证明和历史实验。主证明对任意正整数长度成立，不依赖有限参数表。旧版 Mathlib 证明含原生计算证书，保留作对照。小图枚举只用于测试程序。

作者 Jianqiu Zheng，重庆第二师范学院数学与大数据学院。研究草稿尚未经同行评审。研究、证明探索、Lean 形式化、核验和写作过程中使用了 OpenAI 的 GPT 系列模型。
