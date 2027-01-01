/-
Copyright (c) 2027 Henryk Trappmann.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Henryk Trappmann
-/
import Mathlib

/-!
# Tetration for natural numbers

The first example of the wiki page
[Introduction to Lean](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean).
-/

namespace TetrationForum.Introduction

/-- `tet b n` is b[4]n for natural numbers: b[4]0 = 1 and b[4](n+1) = b^(b[4]n). -/
def tet (b : ℕ) : ℕ → ℕ
  | 0     => 1
  | n + 1 => b ^ tet b n

/-- For b > 1, b[4]n < b[4](n+1). -/
theorem tet_lt_succ (b n : ℕ) (hb : 1 < b) :
    tet b n < tet b (n + 1) := by
  induction n with
  | zero => simpa [tet] using hb
  | succ n ih => exact Nat.pow_lt_pow_right hb ih

end TetrationForum.Introduction
