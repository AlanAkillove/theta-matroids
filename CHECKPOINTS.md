# Series checkpoints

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
