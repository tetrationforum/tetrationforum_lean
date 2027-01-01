# Lean proofs of the Tetration Forum

[![Lean](https://github.com/tetrationforum/tetrationforum_lean/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/tetrationforum/tetrationforum_lean/actions/workflows/lean.yml)

Proofs about tetration, iteration and related topics, checked by the proof assistant Lean. Everybody can contribute,
also without knowing Lean or Git: see [CONTRIBUTING.md](CONTRIBUTING.md).

| Place | What it is for |
|---|---|
| [Tetration Forum](https://tetrationforum.org) | ideas, questions, discussion |
| [Hyperoperations Wiki](https://tetrationforum.org/hyperops_wiki/) | definitions and what is known |
| this repository | what is checked by Lean |

## Entries and the people behind them

<!-- table: start -->
| Entry | Theorem by | Lean by | Statement read by | Builds on | Wiki |
|---|---|---|---|---|---|
| [**Introduction**](TetrationForum/Introduction/README.md): Two short theorems on tetration and Abel functions | well known | Henryk Trappmann, with Claude (AI) | not yet | – | [Introduction to Lean](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean) |
<!-- table: end -->

"Theorem by" names who found the theorem and its proof, "Lean by" who wrote the Lean proof. "Statement read by" names a
person, not the author of the Lean proof, who compared the Lean statement with its description in words. Lean checks the
proof, but not whether the statement says what was meant.

## How it is organized

Each contribution is an entry with its own folder in `TetrationForum`: the Lean files, a README, and in `text` the proof in classical
form (LaTeX and PDF). **The name of an entry never changes, and no entry is removed.** So you can link to an entry, for example
`https://github.com/tetrationforum/tetrationforum_lean/tree/main/TetrationForum/Introduction`, and the link keeps working.

There are no folders for topics. How the results belong together is explained in the articles of the
[wiki](https://tetrationforum.org/hyperops_wiki/), which link to the entries.

### Definitions to use

If a definition exists already, import it instead of writing it again. Then theorems of different people fit together.

| Object | Lean | Entry |
|---|---|---|
| b\[4\]n for natural b and n | `TetrationForum.Introduction.tet` | [Introduction](TetrationForum/Introduction/README.md) |

## Check the proofs yourself

Install [Lean](https://lean-lang.org/install/), download this repository and run in its directory

    lake exe cache get
    lake build

The first command downloads the library Mathlib, which needs several gigabytes. GitHub runs the same check for every
change, and also makes sure that no proof contains `sorry` or uses an axiom other than the three standard ones.

## License

[Apache 2.0](LICENSE). The authors are named in the table above and at the top of each Lean file.
