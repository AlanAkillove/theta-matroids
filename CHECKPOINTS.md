# Verified revisions for ordinary log-concavity

The three studies share one proof. The workflows for I and II check out
the same full commit of III. Each link below records a successful hosted run.

| Study | Revision | Shared proof | Other checks |
|---|---|---|---|
| I | [31b8512](https://github.com/AlanAkillove/theta-nnn-one-lean/tree/31b8512dc51e057ed9480c9e989dca12c9d06b46) | [Core](https://github.com/AlanAkillove/theta-nnn-one-lean/actions/runs/52503972886) | [Original Mathlib project](https://github.com/AlanAkillove/theta-nnn-one-lean/actions/runs/52503972896) |
| II | [dacd0c7](https://github.com/AlanAkillove/theta-abc-one/tree/dacd0c7e77d53c926a6d86b187fd9a454563b9b2) | [Core](https://github.com/AlanAkillove/theta-abc-one/actions/runs/52504096014) | [Exact checks](https://github.com/AlanAkillove/theta-abc-one/actions/runs/52504096030) |
| III | [52e97c8](https://github.com/AlanAkillove/theta-u34/tree/52e97c8678b5b0bb29160fee5afb2954d3ae83d2) | [Full build and tests](https://github.com/AlanAkillove/theta-u34/actions/runs/52503818834) | [Proof guide](https://github.com/AlanAkillove/theta-u34/blob/main/PROOF.md) |

To reproduce the common argument, use Python 3.12 and Lean 4.31.0.

~~~sh
git clone https://github.com/AlanAkillove/theta-u34.git
cd theta-u34
git checkout 52e97c8678b5b0bb29160fee5afb2954d3ae83d2
python formalization/check.py --core
~~~

The core checks 64 modules and 144 axiom reports. The permitted
dependencies are propext, Classical.choice and Quot.sound.
The full build checks 110 modules and 236 reports. The original
Mathlib proof in I uses native certificates. The interpolation grid in II
and the small graph tests here are separate from the shared argument.

[Hub test runs](https://github.com/AlanAkillove/theta-matroids/actions/workflows/checks.yml) · [Reproduction guide](ROADMAP.md) · [Historical revisions](HISTORY.md)
