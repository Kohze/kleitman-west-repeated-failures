import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Trades

theorem obstruction (a b c d t : ℝ)
    (sum : a+b=c+d) (hin : t ≤ a) (hin' : t ≤ b)
    (hout : c < t) (hout' : d < t) : False := by linarith

theorem lift (a b c d u : ℤ) (h : a+b=c+d) :
    (a+u)+(b+u)=(c+u)+(d+u) := by linarith

theorem complement (a b c d v : ℤ) (h : a+b=c+d) :
    (v-c)+(v-d)=(v-a)+(v-b) := by linarith

-- Both sample spaces have at least b elements. The disjoint menus
-- have a total of at most y-1 hits.
theorem expectation (b y m n p q : ℝ) (hb : 0 < b) (hy : y ≤ b)
    (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hm : b ≤ m) (hn : b ≤ n) (hits : p*m+q*n ≤ y-1) :
    p+q < 1 := by
  by_contra bad
  have large := mul_le_mul_of_nonneg_right (le_of_not_gt bad) hb.le
  linarith [mul_le_mul_of_nonneg_left hm hp, mul_le_mul_of_nonneg_left hn hq]

theorem collected (B Q P Z x i a w R L V E : ℝ)
    (hr : R = w-Z) (hx : 0 ≤ x)
    (hi : a+i ≤ Q)
    (hrow : E ≤ L + (Z-w)*B + P + (2*a+i)*x - 2*Q*(w+x) - V)
    (hc : P ≤ 2*Q*w) (hv : -(Q-a)*x ≤ V) :
    E ≤ L-R*B := by
  linarith [mul_le_mul_of_nonneg_right hi hx,
      congrArg (fun z : ℝ => z*B) hr]

#print axioms obstruction
#print axioms lift
#print axioms complement
#print axioms expectation
#print axioms collected

end Trades
