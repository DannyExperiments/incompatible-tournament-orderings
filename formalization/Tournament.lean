import Std

namespace TournamentWitness

abbrev V := Fin 11

def orderP : List V := [0,2,10,3,1,4,6,9,5,7,8]
def orderQ : List V := [1,0,2,6,9,5,7,8,10,4,3]

/-- Adjacency in the five-cycle with shadows and an apex (Grötzsch graph). -/
def auxiliary (u v : V) : Bool :=
  let a := min u.val v.val
  let b := max u.val v.val
  if b == 10 then 5 ≤ a && a < 10
  else a < 5 && ((a+1)%5 == b%5 || (b+1)%5 == a%5)

/-- Orient every pair forward in P, except the edges of the auxiliary graph. -/
def arc (u v : V) : Bool :=
  u != v && ((decide (orderP.idxOf u < orderP.idxOf v)) != auxiliary u v)

def backedge (order : List V) (u v : V) : Bool :=
  (arc u v && decide (order.idxOf v < order.idxOf u)) ||
  (arc v u && decide (order.idxOf u < order.idxOf v))

def Proper {k : Nat} (order : List V) (f : V → Fin k) : Prop :=
  ∀ u v, backedge order u v = true → f u ≠ f v

def color4 (v : V) : Fin 4 :=
  if v.val = 10 then 3 else if v.val%5 = 4 then 2
  else if v.val%5%2 = 0 then 0 else 1

def color3 (v : V) : Fin 3 :=
  if ([1,0,2] : List V).contains v then 0
  else if ([4,3] : List V).contains v then 2 else 1

theorem orders : orderP.Perm (List.finRange 11) ∧
    orderQ.Perm (List.finRange 11) := by decide +kernel

theorem tournament : ∀ u v : V, u ≠ v → arc u v != arc v u := by decide +kernel

theorem triangle_free : ∀ u v w : V, backedge orderP u v = true →
    backedge orderP v w = true → backedge orderP w u = false := by decide +kernel

theorem four_colorable : Proper orderP color4 := by unfold Proper; decide +kernel
theorem other_three_colorable : Proper orderQ color3 := by unfold Proper; decide +kernel

def orig (i : Fin 5) : V := ⟨i.val,by omega⟩
def shadow (i : Fin 5) : V := ⟨5+i.val,by omega⟩
def next (i : Fin 5) : Fin 5 := i + 1

/-- These are exactly the edges needed in the five-cycle recoloring argument. -/
theorem five_cycle_edges : ∀ i : Fin 5,
    backedge orderP (orig i) (orig (next i)) = true ∧
    backedge orderP (shadow i) (orig (next i)) = true ∧
    backedge orderP (orig i) (shadow (next i)) = true ∧
    backedge orderP (shadow i) 10 = true := by decide +kernel

set_option maxRecDepth 3000
set_option maxHeartbeats 2000000
set_option synthInstance.maxSize 500
theorem odd_cycle_obstruction (c a b d e f : Fin 3) :
    a ≠ c → b ≠ c → d ≠ c → e ≠ c → f ≠ c →
    a ≠ b → b ≠ d → d ≠ e → e ≠ f → f ≠ a → False := by
  revert c a b d e f
  decide +kernel

theorem not_three_colorable : ¬ ∃ f : V → Fin 3, Proper orderP f := by
  rintro ⟨f,h⟩
  let g (i : Fin 5) := if f (orig i) = f 10 then f (shadow i) else f (orig i)
  have avoids (i : Fin 5) : g i ≠ f 10 := by
    unfold g
    split
    · exact h _ _ (five_cycle_edges i).2.2.2
    · assumption
  have edge (i : Fin 5) : g i ≠ g (next i) := by
    obtain ⟨ho,hs,ht,_⟩ := five_cycle_edges i
    have oo := h _ _ ho
    have so := h _ _ hs
    have os := h _ _ ht
    unfold g
    split <;> split <;> grind
  exact odd_cycle_obstruction (f 10) (g 0) (g 1) (g 2) (g 3) (g 4)
    (avoids 0) (avoids 1) (avoids 2) (avoids 3) (avoids 4)
    (edge 0) (edge 1) (edge 2) (edge 3) (edge 4)

/-- A seven-vertex subtournament already obstructs any two forward color classes. -/
def sevenAt {α} (a b c d e f g : α) (i : Fin 7) : α :=
  match i.val with
  | 0 => a | 1 => b | 2 => c | 3 => d | 4 => e | 5 => f | _ => g

def small : Fin 7 → V := sevenAt 0 1 2 3 4 5 7

def directedTriangle (a b c : V) : Bool := arc a b && arc b c && arc c a

theorem sevenObstruction : ∀ a b c d e f g : Fin 2,
    ∃ x y z : Fin 7, directedTriangle (small x) (small y) (small z) = true ∧
      sevenAt a b c d e f g x = sevenAt a b c d e f g y ∧
      sevenAt a b c d e f g y = sevenAt a b c d e f g z := by decide +kernel

theorem monochromatic_cycle (color : V → Fin 2) :
    ∃ u v w, directedTriangle u v w = true ∧ color u = color v ∧ color v = color w := by
  have hr (i : Fin 7) : sevenAt (color 0) (color 1) (color 2) (color 3)
      (color 4) (color 5) (color 7) i = color (small i) := by
    unfold small sevenAt
    split <;> rfl
  obtain ⟨x,y,z,h,ha,hb⟩ := sevenObstruction (color 0) (color 1) (color 2)
    (color 3) (color 4) (color 5) (color 7)
  exact ⟨small x,small y,small z,h,by simpa only [hr] using ha,by simpa only [hr] using hb⟩

private theorem index_distinguishes (l : List V) (x y : V) (hx : x ∈ l)
    (hy : y ∈ l) (he : l.idxOf x = l.idxOf y) : x = y := by
  induction l with
  | nil => simp at hx
  | cons a t ih =>
    by_cases hx' : x = a <;> by_cases hy' : y = a <;>
      simp_all [List.idxOf_cons, cond_eq_ite, beq_iff_eq]
    apply ih
    simpa [Ne.symm hx', Ne.symm hy'] using he

theorem no_two_any_order (order : List V) (hp : order.Perm (List.finRange 11)) :
    ¬ ∃ color : V → Fin 2, Proper order color := by
  rintro ⟨color, hc⟩
  obtain ⟨x,y,z,hCycle,hxy,hyz⟩ := monochromatic_cycle color
  have forward (a b : V) (hab : arc a b = true) (same : color a = color b) :
      order.idxOf a ≤ order.idxOf b := by
    apply Nat.le_of_not_gt
    intro h
    exact hc a b (by simp [backedge,hab,h]) same
  simp only [directedTriangle, Bool.and_eq_true] at hCycle
  have xy := forward x y hCycle.1.1 hxy
  have yz := forward y z hCycle.1.2 hyz
  have zx := forward z x hCycle.2 (hxy.trans hyz).symm
  have eq := index_distinguishes order x y (hp.mem_iff.mpr (List.mem_finRange x))
    (hp.mem_iff.mpr (List.mem_finRange y)) (by omega)
  have hl := hCycle.1.1
  simp [eq,arc] at hl

#print axioms no_two_any_order
#print axioms orders
#print axioms tournament
#print axioms triangle_free
#print axioms four_colorable
#print axioms other_three_colorable
#print axioms not_three_colorable
end TournamentWitness
