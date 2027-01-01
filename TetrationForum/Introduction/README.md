# Two short theorems on tetration and Abel functions

- **Theorem by:** well known
- **Lean by:** Henryk Trappmann, with Claude (AI)
- **Statement read by:** not yet
- **Wiki:** [Introduction to Lean](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean)
- **Forum:** –

The examples of the wiki page. They show what an entry in this repository looks like. To start your own entry, copy this folder.
The proofs in classical form: [introduction.pdf](text/introduction.pdf) ([LaTeX](text/introduction.tex)).

## What is proved

| Theorem | Content |
|---|---|
| `tet_lt_succ` ([Tetration.lean](Tetration.lean)) | for natural numbers b > 1 and n: b\[4\]n < b\[4\](n+1) |
| `abel_iterate` ([AbelFunction.lean](AbelFunction.lean)) | if α(f(x)) = α(x) + 1 for all x, then α(fⁿ(x)) = α(x) + n for natural n |

How to read the definitions:

| Lean | Meaning |
|---|---|
| `tet b n` | b\[4\]n, with b\[4\]0 = 1 |
| `f^[n]` | the n-th iterate of f |

## What is not proved

Nothing is said about tetration for real heights, and not that a function α with this property exists.
