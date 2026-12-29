# Historical checkpoints

These notes describe earlier revisions only. See [current checks](CHECKPOINTS.md) for the completed four-path proof.

## 01 · Exact counts and union profiles

Each row links a tested Git revision and its successful GitHub Actions run. The hub revision precedes the documentation commit that records it.

| Repository | Revision | Hosted check |
|---|---|---|
| theta-matroids | [113e28b](https://github.com/AlanAkillove/theta-matroids/tree/113e28b4e1c8ad8cf136efe5ba61a5a867fa2256) | [Graph closure, exact gaps and SVG regeneration](https://github.com/AlanAkillove/theta-matroids/actions/runs/51700567585) |
| theta-nnn-one-lean | [26ee63f](https://github.com/AlanAkillove/theta-nnn-one-lean/tree/26ee63f95d395919ea978b61af9c2b3d2ac5a370) | [Lean project build](https://github.com/AlanAkillove/theta-nnn-one-lean/actions/runs/51674873424) |
| theta-abc-one | [68fb2f3](https://github.com/AlanAkillove/theta-abc-one/tree/68fb2f38463e1fd431cfe0c7cff643e8152e754c) | [Interpolation grid, certificate regeneration and finite blocks](https://github.com/AlanAkillove/theta-abc-one/actions/runs/51700568721) |
| theta-u34 | [f57d010](https://github.com/AlanAkillove/theta-u34/tree/f57d010e5a66f167b2aaf71a56cf8ed614a11a37) | [Union pairs, proxy regression and bounded extension scan](https://github.com/AlanAkillove/theta-u34/actions/runs/51700568580) |

To reproduce a row, use a fresh clone, check out its linked commit and run the commands in the workflow at that revision. The three Python workflows use Python 3.12. Study I pins its Lean toolchain separately.

The build for Study I does not audit axiom dependencies. Study II verifies the degree bounds of the stored polynomial and its 343 evaluations. The interpolation argument is in its README. Study III compares bivariate coefficients for 11 tuples and reproduces the defect in the earlier model. Its Lean prototype remains unpublished. No general four-parameter proof is certified by these checks.

## 02 · Lean dependencies and a local obstruction

| Study | Revision | Hosted check |
|---|---|---|
| I | [19a39a1](https://github.com/AlanAkillove/theta-nnn-one-lean/tree/19a39a19bae6cb7046e6e6323b845aa02453ecc7) | [Build and final axiom reports](https://github.com/AlanAkillove/theta-nnn-one-lean/actions/runs/51701265721) |
| III | [d129440](https://github.com/AlanAkillove/theta-u34/tree/d129440c3fcd78085cdea25562e17568ea3fd7f7) | [Two independent block counts](https://github.com/AlanAkillove/theta-u34/actions/runs/51701743865) |

The hub and Study II computations are unchanged from checkpoint 01. At the pinned revision of Study I, each final declaration reports `propext`, `Classical.choice`, `Quot.sound` and 82 entries from `native_decide`. Neither list includes `sorryAx`. The native certificates rely on compiled computation. The workflow checks for placeholders and prints the complete lists for review.

Study III now reconstructs the local value −27 at profile (1,3,3,3) from both class occupancies and labelled sets. The two methods agree on all 35 sorted profiles with entries in 0 through 3. A local negative contribution alone does not determine the sign after summing over all unions.

## Study III · Research draft 1.0

[Revision 24fb314](https://github.com/AlanAkillove/theta-u34/tree/24fb314949e10836278abf0106dc03c99bb11e91) publishes the PDF, TeX and the paired Lean model. [Hosted checks passed](https://github.com/AlanAkillove/theta-u34/actions/runs/51748924569) for the Python checks and Lean build. This supersedes the earlier prototype. The main inequality remains conditional in Lean.

## Study III · One short class

[Revision 6abb993](https://github.com/AlanAkillove/theta-u34/tree/6abb993f367dccff00a59262820a41883c5c2fc6) proves the small-union case and the global inequality at every positive index except two when at least one class has size at most one. [Hosted checks passed](https://github.com/AlanAkillove/theta-u34/actions/runs/51751773935).
