# Introduction

Two short theorems from the wiki page
[Introduction to Lean](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean).
They show what a topic in this repository looks like. To start your own topic, copy this folder to `Classics` or `ForumMethods`.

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
