# A degree-7 Boolean function with sensitivity 22

**Claim.** There is a Boolean function f on 22 variables with real degree 7 that is sensitive to
all 22 variables at the all-zero input: f(0) = 0 and f(e_i) = 1 for i = 1..22.

So the largest sensitivity of a Boolean function of degree at most 7 is between 22 and 28. The upper
bound 28 is the theorem `maxSensitivity_le_twentyeight_of_deg_le_seven` in
[Challenge.lean](https://github.com/exusiaiwei/degree-sensitivity-lean/blob/f7a8c3809d42ae46e320923751cfc1deb499f9f9/Challenge.lean)
of the Lean formalization exusiaiwei/degree-sensitivity-lean (commit `f7a8c38`).

This relates to constant 37a of
[teorth/optimizationproblems](https://teorth.github.io/optimizationproblems/constants/37a.html),
the degree-sensitivity exponent C37 = sup log s(f) / log deg(f). **It is not a new bound on C37.**
The exponent here is log 22 / log 7 ≈ 1.588, below Kushilevitz's log 6 / log 3 ≈ 1.631. Degree 7
would need sensitivity 24 to beat it.

## The function

    f(x1..x22) = g( K(x1..x6), K(x7..x12), NAE(x13,x14,x15), NAE(x16,x17,x18), x19, x20, x21, x22 )

- K is Kushilevitz's 6-bit function, degree 3, in the form given on the 37a page:

      K(z1..z6) = sum of z_i  -  sum of z_i z_j over all pairs i < j
                  + z1z3z4 + z1z2z5 + z1z4z5 + z2z3z4 + z2z3z5
                  + z1z2z6 + z1z3z6 + z2z4z6 + z3z5z6 + z4z5z6

- NAE is not-all-equal on 3 bits, degree 2.
- g is an 8-bit function. Bit i of the number below is g(y1..y8), where
  i = y1 + 2·y2 + 4·y3 + ... + 128·y8.

      0x11180530f35fe7778111a355c533e7778111c533a355e7778111035f053f777e

The degree stays at 7 because every monomial of g has weighted degree at most 7 when y1, y2 have
weight 3, y3, y4 have weight 2 and y5..y8 have weight 1. The same idea gives the known 13-variable
function of degree 5 in the Lean repository above.

## Check it

    python3 -I verify22.py

Standard library only, a few seconds. It builds all 2^22 values of f, computes the coefficients of
its multilinear polynomial exactly, and prints:

    variables: 22
    f(0): 0
    sensitivity at 0: 22
    exact degree: 7
    VALID

## What is and is not claimed

- The function above is correct. The checker does not depend on how it was found.
- 22 is one more than the composition NAE(F, K, K) gives, where F is NAE composed with itself
  (9 + 6 + 6 = 21 variables, degree 7).
- I found no earlier record of a degree-7 function with sensitivity 22. I have not done an
  exhaustive literature search.
- Nothing here says 22 is the maximum.

## AI use

The function was found by computer search with Claude Fable 5.2 (Anthropic). I ran the checker
myself.
