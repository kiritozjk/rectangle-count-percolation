import Std

/-! P01 finite 2x3 certificate, first Lean draft. No Mathlib dependency.
    Revised after first Lean run; full empiricalGap still awaiting successful compilation.
    Codes are row-major six-bit integers 0..63. -/
namespace P01

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

def wet (x i : Nat) : Bool := (x / 2^(5-i)) % 2 == 1

def adjacent (i j : Nat) : Bool :=
  (i / 3 == j / 3 && (i % 3 + 1 == j % 3 || j % 3 + 1 == i % 3)) ||
  (i % 3 == j % 3 && (i / 3 + 1 == j / 3 || j / 3 + 1 == i / 3))

def reach (x : Nat) : Nat → List Nat
  | 0 => [0, 3].filter (wet x)
  | n+1 => (List.range 6).filter (fun i =>
      wet x i && ((reach x n).contains i || (reach x n).any (adjacent i)))

def crossing (x : Nat) : Int :=
  if (reach x 5).contains 2 || (reach x 5).contains 5 then 1 else 0

abbrev Feature := List Nat × Nat

def countOn (r : List Nat) (x : Nat) : Nat :=
  (r.filter (wet x)).length

def hit (f : Feature) (x : Nat) : Int :=
  if countOn f.1 x == f.2 then 1 else 0

def rectangles : List (List Nat) := [[0],[0,1],[0,1,2],[1],[1,2],[2],[0,3],[0,1,3,4],[0,1,2,3,4,5],[1,4],[1,2,4,5],[2,5],[3],[3,4],[3,4,5],[4],[4,5],[5]]
def pairs : List (List Nat) := [[0,1],[0,2],[0,3],[0,4],[0,5],[1,2],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[3,4],[3,5],[4,5]]

def features : List Feature :=
  (rectangles ++ pairs).flatMap (fun r =>
    (List.range (r.length+1)).map (fun k => (r,k)))

-- For a pair, the count-2 probability plus singleton probabilities
-- determines the entire joint binary distribution.
def terms : List (Int × Feature) :=
  [(-1, ([1], 1)),
   (-1, ([4], 1)),
   (1, ([0,1], 2)),
   (1, ([1,2], 2)),
   (1, ([3,4], 2)),
   (1, ([4,5], 2)),
   (-1, ([0,3], 2)),
   (-1, ([2,5], 2)),
   (1, ([1,4], 2)),
   (1, ([0,1,2], 3)),
   (1, ([3,4,5], 3)),
   (-2, ([0,1,3,4], 4)),
   (-2, ([1,2,4,5], 4)),
   (1, ([0,1,2,3,4,5], 4)),
   (3, ([0,1,2,3,4,5], 5)),
   (3, ([0,1,2,3,4,5], 6))]

def linear : List (Int × Feature) → Nat → Int
  | [], _ => 0
  | t::ts, x => t.1 * hit t.2 x + linear ts x

def g := linear terms

def residual (x : Nat) : Int := 3 * crossing x - g x

def total (f : Nat → Int) : List Nat → Int
  | [] => 0
  | x::xs => f x + total f xs

def valid (xs : List Nat) : Prop := ∀ x ∈ xs, x < 64

def sameStats (p q : List Nat) : Prop :=
  ∀ f ∈ features, total (hit f) p = total (hit f) q

theorem cert :
    (List.range 64).all (fun x => decide (0 ≤ residual x ∧ residual x ≤ 1)) = true := by
  decide

theorem pointwise (x : Nat) (hx : x < 64) :
    0 ≤ residual x ∧ residual x ≤ 1 := by
  have h := List.all_eq_true.mp cert x (List.mem_range.mpr hx)
  exact of_decide_eq_true h

theorem termsCertified : terms.all (fun t => features.contains t.2) = true := by
  decide

theorem termMember (t : Int × Feature) (ht : t ∈ terms) : t.2 ∈ features := by
  have h := List.all_eq_true.mp termsCertified t ht
  simpa using h

theorem totalZero (xs : List Nat) : total (fun _ => 0) xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [total, ih]

theorem totalConsTerm (t : Int × Feature) (ts : List (Int × Feature))
    (xs : List Nat) :
    total (linear (t::ts)) xs = t.1 * total (hit t.2) xs + total (linear ts) xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change (t.1 * hit t.2 x + linear ts x) + total (linear (t::ts)) xs =
      t.1 * (hit t.2 x + total (hit t.2) xs) +
        (linear ts x + total (linear ts) xs)
    rw [ih, Int.mul_add]
    omega

theorem equalLinear (p q : List Nat) (hs : sameStats p q)
    (ts : List (Int × Feature))
    (hm : ∀ t ∈ ts, t.2 ∈ features) :
    total (linear ts) p = total (linear ts) q := by
  induction ts with
  | nil =>
    change total (fun _ => 0) p = total (fun _ => 0) q
    rw [totalZero, totalZero]
  | cons t ts ih =>
    have htail : ∀ a ∈ ts, a.2 ∈ features := by
      intro a ha
      exact hm a (by simp [ha])
    have hhead := hs t.2 (hm t (by simp))
    rw [totalConsTerm t ts p, totalConsTerm t ts q, hhead, ih htail]

theorem totalResidual (xs : List Nat) :
    total residual xs = 3 * total crossing xs - total g xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total, residual, ih]
    omega

theorem residualBounds (xs : List Nat) (hv : valid xs) :
    0 ≤ total residual xs ∧ total residual xs ≤ (xs.length : Int) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have ht : valid xs := by
      intro y hy
      exact hv y (by simp [hy])
    have hx := pointwise x (hv x (by simp))
    have hb := ih ht
    simp only [total, List.length_cons, Int.ofNat_succ]
    omega

-- An arbitrary finite multiset of configurations with equal positive
-- sample counts represents a rational probability law. This theorem
-- is deliberately not a statement about arbitrary real-valued weights.
theorem empiricalGap (p q : List Nat) (vp : valid p) (vq : valid q)
    (hlen : p.length = q.length) (hs : sameStats p q) :
    -(p.length : Int) ≤ 3 * (total crossing p - total crossing q) ∧
    3 * (total crossing p - total crossing q) ≤ (p.length : Int) := by
  have hg : total g p = total g q := equalLinear p q hs terms termMember
  have hp := residualBounds p vp
  have hq := residualBounds q vq
  rw [totalResidual] at hp hq
  omega

def witnessP : List Nat := [11,20,42,45,51,51]
def witnessQ : List Nat := [12,19,43,43,50,53]

theorem witnessHist :
    features.all (fun f => decide (total (hit f) witnessP = total (hit f) witnessQ)) = true := by
  decide

theorem witnessStats : sameStats witnessP witnessQ := by
  intro f hf
  exact of_decide_eq_true (List.all_eq_true.mp witnessHist f hf)

theorem witnessGap : witnessP.length = 6 ∧ witnessQ.length = 6 ∧
    total crossing witnessP = 2 ∧ total crossing witnessQ = 0 := by
  decide

theorem witnessValidP : valid witnessP := by
  have h : witnessP.all (fun x => decide (x < 64)) = true := by decide
  intro x hx
  exact of_decide_eq_true (List.all_eq_true.mp h x hx)

theorem witnessValidQ : valid witnessQ := by
  have h : witnessQ.all (fun x => decide (x < 64)) = true := by decide
  intro x hx
  exact of_decide_eq_true (List.all_eq_true.mp h x hx)

#print axioms cert
#print axioms pointwise
#print axioms empiricalGap
#print axioms witnessStats
#print axioms witnessGap
#print axioms witnessValidP
#print axioms witnessValidQ

end P01
