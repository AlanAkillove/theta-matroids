# Maintaining the four-path proof

Keep the reader's route short. The [overview](README.md) explains the
obstruction, [two pages](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf) cover Studies I and II,
and [seven pages](https://github.com/AlanAkillove/theta-u34/blob/main/paper/FourPaths.pdf) give the general proof.
The [Lean guide](https://github.com/AlanAkillove/theta-u34/blob/main/PROOF.md) maps each argument to its source.

## When revising the argument

- Check that the counts refer to Whitney numbers of the second kind, in corank order.
  State the convention at ranks one and two.
- Explain a comparison for arbitrary class sizes before introducing
  calculations. A finite grid may test a program, but cannot support a
  proof step in this reading path.
- Keep the distinction between a local difference of −27 and the global gap.
- Rebuild the PDF from its TeX source. Run the shared core proof, inspect
  the axiom reports and update both pinned workflows together.
- Keep the English and Chinese introductions consistent. Place historical
  computations and extensions behind links.

## Reproduce the examples

From this repository with Python 3.10 or later, run

~~~sh
python theta_matroids.py
python -m unittest -v
python figure.py
git diff --exit-code -- assets/theta.svg
~~~

The tests compare the calculator with direct flat counts on small graphs
and a separate full-sequence scan. A large-input test guards the degree-three
truncation. The [revision record](CHECKPOINTS.md) links the proof builds.
