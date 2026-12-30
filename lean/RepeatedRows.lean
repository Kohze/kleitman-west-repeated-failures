import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace RepeatedRows

noncomputable def C (x : ℝ) : ℝ := x*(x-1)/2

theorem rowIncrement (B q : ℝ) :
    q*C B+C q*(B-q+1)+C (B-q)+2*q*(B-q) =
    (q+1)*C B+C (q+1)*(B-(q+1)+1) := by unfold C; ring

theorem centerContribution (B q : ℝ) :
    C q*B+C q*(2*B-(B-1))+C q*(q-2) =
    C q*(2*B+q-1) := by ring

theorem rowGap (B q f : ℝ) :
    (q*C B+C q*(2*B+q-1)+C (f-C q)+q*(f-C q)) -
    (q*C B+C q*(B-q+1)+C (f+C q)+2*q*(f+C q)) =
    C q*(B-q-1)-q^2*f := by unfold C; ring

theorem rowTwo (B f : ℝ) :
    C 2*(B-2-1)-2^2*f=B-3-4*f := by unfold C; ring

theorem rowThree (B f : ℝ) :
    C 3*(B-3-1)-3^2*f=3*(B-4)-9*f := by unfold C; ring

theorem meeting (q t : ℝ) (h : 2*q*t=q-1) :
    (1+t)*C q+2*q*t=(2-t)*C q+q*t := by
  unfold C
  have hh := congrArg (fun x : ℝ => x*q) h
  linarith only [hh]

theorem mixedAtMeeting (s q t : ℝ) (h : 2*q*t=q-1) :
    2*q*((2-t)*C q+q*t-((2-t)*C q-(1-2*t)*C s-(2-t)*(s-1)*(q-s)+2*s*t)) =
    (q-s)*(q-s-1)+2*q*(2-t)*(s-1)*(q-s) := by
  unfold C
  have hh := congrArg (fun x : ℝ => x*(q-s^2-s)) h
  linarith only [hh]

theorem mixedAtZero (s q : ℝ) (hs : 1 ≤ s) (hq : s ≤ q) :
    2*C q-C s-2*(s-1)*(q-s) ≤ 2*C q := by
  have h₁ := mul_nonneg (show 0 ≤ s by linarith) (sub_nonneg.mpr hs)
  have h₂ := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr hq)
  unfold C
  linarith only [h₁,h₂]

theorem mixedAtHalf (s q : ℝ) (hs : 1 ≤ s) (hq : s < q) :
    (2-1/2)*C q-(2-1/2)*(s-1)*(q-s)+s < (1+1/2)*C q+q := by
  have h := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr hq.le)
  linarith only [h,hq]

theorem superaddFirst (x y : ℝ) :
    (x+y)^2-x^2-y^2=2*x*y := by ring

theorem superaddSecond (x y : ℝ) :
    1+(x+y-1)^2-x^2-y^2=2*(1-x)*(1-y) := by ring

theorem excessCharge (x : ℝ) :
    x^2-2*(x-1)=1+(x-1)^2 := by ring

theorem holeMargin (r a j : ℝ) :
    2*r*a-((2*r-3-j)*a+j+2*a)=a-j*(1-a) := by ring

theorem singletonMargin (r a j : ℝ) :
    (2*r-j)*a-(2*((r-j-1)-1)+2*a)=j+2-(2*r-j-2)*(1-a) := by ring

theorem oneExterior (r a j : ℝ) :
    (2*r-j)*a-((r-2)*a+1-a+(r-j-1)+2*a)=1-(r+1-j)*(1-a) := by ring

theorem twoExterior (r a j : ℝ) :
    (2*r-j)*a-(r-2+(r-j-1)+a)=2-(2*r-1-j)*(1-a) := by ring

theorem doubleMarginPositive (r j a : ℝ) (h : (r+1)*(1-a)<1)
    (hj : 0 ≤ j) (ha : a ≤ 1) : 0 < 2-(2*r-1-j)*(1-a) := by
  have hh := mul_nonneg (show 0 ≤ 3+j by linarith) (sub_nonneg.mpr ha)
  linarith only [hh,h]

end RepeatedRows

#print axioms RepeatedRows.rowIncrement
#print axioms RepeatedRows.centerContribution
#print axioms RepeatedRows.rowGap
#print axioms RepeatedRows.rowTwo
#print axioms RepeatedRows.rowThree
#print axioms RepeatedRows.meeting
#print axioms RepeatedRows.mixedAtMeeting
#print axioms RepeatedRows.mixedAtZero
#print axioms RepeatedRows.mixedAtHalf
#print axioms RepeatedRows.superaddFirst
#print axioms RepeatedRows.superaddSecond
#print axioms RepeatedRows.excessCharge
#print axioms RepeatedRows.holeMargin
#print axioms RepeatedRows.singletonMargin
#print axioms RepeatedRows.oneExterior
#print axioms RepeatedRows.twoExterior
#print axioms RepeatedRows.doubleMarginPositive
