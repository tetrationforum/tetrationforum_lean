# Lean proofs of the Tetration Forum

[![Lean](https://github.com/tetrationforum/tetrationforum_lean/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/tetrationforum/tetrationforum_lean/actions/workflows/lean.yml)

Proofs about tetration, iteration and related topics, checked by the proof assistant Lean. Everybody can contribute,
also without knowing Lean or Git: see [CONTRIBUTING.md](CONTRIBUTING.md).

| Place | What it is for |
|---|---|
| [Tetration Forum](https://tetrationforum.org) | ideas, questions, discussion |
| [Hyperoperations Wiki](https://tetrationforum.org/hyperops_wiki/) | definitions and what is known |
| this repository | what is checked by Lean |

## Structure

| Folder | Content | May import |
|---|---|---|
| [`Basics`](TetrationForum/Basics/README.md) | definitions and lemmas that several topics use | Mathlib |
| [`Classics`](TetrationForum/Classics/README.md) | theorems from the refereed literature | Mathlib, `Basics` |
| [`ForumMethods`](TetrationForum/ForumMethods/README.md) | methods and results from the forum | everything |

Each of them contains one folder per topic: the Lean files, a short README, and in `text` the proof in classical form (LaTeX and PDF). What counts is where the theorem comes from, not how good it is.

## Results and the people behind them

"Theorem by" names who found the theorem and its proof, "Lean by" who wrote the Lean proof. "Statement read by" names a
person, not the author of the Lean proof, who compared the Lean statement with its description in words. Lean checks the proof, but not
whether the statement says what was meant.

### Basics

| Result | Theorem by | Lean by | Statement read by | More |
|---|---|---|---|---|
| [Introduction](TetrationForum/Basics/Introduction/README.md): b\[4\]n < b\[4\](n+1); Abel functions and iterates | well known | Henryk Trappmann, with Claude (AI) | not yet | [wiki](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean) |

### Classics

None yet.

### Forum methods

None yet.

## Check the proofs yourself

Install [Lean](https://lean-lang.org/install/), download this repository and run in its directory

    lake exe cache get
    lake build

The first command downloads the library Mathlib, which needs several gigabytes. GitHub runs the same check for every
change, and also makes sure that no proof contains `sorry` or uses an axiom other than the three standard ones.

## License

[Apache 2.0](LICENSE). The authors are named in the table above and at the top of each Lean file.
