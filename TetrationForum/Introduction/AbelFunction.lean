/-
Copyright (c) 2027 Henryk Trappmann.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Henryk Trappmann
-/
import Mathlib

/-!
# Abel functions and iteration

An example of the wiki page
[Introduction to Lean](https://tetrationforum.org/hyperops_wiki/index.php?title=Introduction_to_Lean).
-/

namespace TetrationForum.Introduction

/-- If α(f(x)) = α(x) + 1 for all x, then α(fⁿ(x)) = α(x) + n, where fⁿ is the n-th iterate of f. -/
theorem abel_iterate {X : Type*} (f : X → X) (α : X → ℝ)
    (h : ∀ x, α (f x) = α x + 1) (n : ℕ) (x : X) :
    α (f^[n] x) = α x + n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', h, ih]
    push_cast
    ring

end TetrationForum.Introduction
