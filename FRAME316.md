# A simple near-resolvable 2-(316,9,8) design

This is t = 35 of [Abel (2017), Lemma 6.7, Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14), one of the 26 possible exceptions listed there. The certificate files are `sol316.json` and `build316.py`. Run `python build316.py 316.json` to rebuild, check and export all 316 rounds.

## Construction

Use the nonabelian group `G = F9 × D34` of order 306, where `F9 = F3[X]/(X^2 - X - 1)` encodes `a = u + wX` (`u, w ∈ {0, 1, 2}`) as `u + 3w ∈ {0, …, 8}`, and `D34 = Z17 ⋊ Z2` has elements `(k, y)` (`k ∈ Z2`, `y ∈ Z17`). Label `(k, a, y) ∈ G` by `153k + 17a + y ∈ {0, …, 305}`. The product is:

`(k, a, y) · (l, b, z) = (k ⊕ l, a + b, y + (-1)^k z mod 17)`.

Take the subgroup `H = {(k, a, 0) : k ∈ Z2, a ∈ F9}` of order 18. Its 17 left cosets are the fibers `F_y = {(k, a, y) : k ∈ Z2, a ∈ F9}` for `y ∈ Z17`: multiplying any `t = (k, a, y)` on the right by all elements of `H` gives exactly `F_y`. Adjoin an extra fiber `I` of 9 points labeled `306` through `314`.

The subgroup is not normal. Conjugating `(1,0,0)` by `(0,0,1)` gives `(1,0,2)`, outside `H`. The argument uses only left cosets. For finite points `u, v`, the equivalence `u⁻¹v ∈ H ⇔ v ∈ uH` identifies same-fiber pairs. Left multiplication preserves `u⁻¹v` and permutes the fibers.

Let `T(k, a, y) = (k, Xa, 2y mod 17)` (where `X(u + wX) = w + (u + w)X` over `F3`), an automorphism of `G` of order 8 that stabilizes `H`. Form the partial parallel class `P` missing `F_0 = H` from:
- the fixed short octad `short` (the single `T`-orbit `[33, 66, 81, 128, 35, 104, 140, 93]`), and
- the 8 `T`-images of each of the 4 moving blocks in `moving` (1 octad and 3 nonads), counting the identity.

These 9 octads and 24 nonads partition all `288` elements of `G \ H` (`y ≠ 0`). Adjoin the single transversal graph block `g = [0] + short` (stored in `graphs`), whose 9 elements cover every `a ∈ F9` exactly once and have 9 distinct `y`-coordinates (`0` and the 8 elements of `{1, 2, 4, 8, 9, 13, 15, 16}` mod 17).

Verify the finite left-difference identity over `P ∪ {g}`: every element `d ∈ G \ H` (`y ≠ 0`) occurs exactly 8 times as `x⁻¹y` (`x ≠ y`) within blocks of `P ∪ {g}`, and every element of `H` (`y = 0`) occurs 0 times. The total ordered difference count is `9×56 + 25×72 = 504 + 1800 = 2304 = 288×8`.

- Assign the 9 points of `I` to the 9 octads of `P`, one per octad: `306` to the short octad and `307, …, 314` to the eight images of the moving octad in order. Left-translate all finite entries by each `t ∈ G`, keeping `I` fixed. This yields 306 partial rounds, 18 missing each finite fiber `F_y` (left translation by `t = (k, a, y)` maps `F_0` onto `F_y`). Every point of `I` meets every finite point 8 times.
- For each `a ∈ F9`, take the 34 left translates of `g` by `(k, a, y)` as `k ∈ Z2` and `y ∈ Z17` vary. Because `g` covers all 9 coordinates of `F9` once and left translation by `(k, a, y)` shifts `F9` additively while acting bijectively on `D34`, each of these 9 partial rounds partitions `G` into 34 blocks of size 9 and misses `I`.

Every starter block in `P ∪ {g}` receives all 306 left translations by `G` once. Each occurrence of `x⁻¹y = u⁻¹v` in a starter block gives exactly one translation `t = ux⁻¹` sending `(x,y)` to `(u,v)`. Thus every ordered finite pair in distinct fibers occurs eight times, and no within-fiber pair occurs yet.

## Completing the design

Adjoin the shared point `315`:

- On each finite fiber `F_y` (`y ∈ Z17`, ordered by increasing global label `17m + y` for `m = 0, …, 17`) together with `315` (local label `18`), place the cyclotomic `(19, 9, 8)` near-resolvable design over `Z19` (Abel Lemma 2.1, primitive root `2`): local round `s ∈ {0, …, 18}` consists of the two blocks `{(s + 2^(i + 2j)) mod 19 : j = 0, …, 8}` for `i ∈ {0, 1}`. Local rounds `0` through `17` complete the 18 partial rounds indexed by `t = 17s + y` missing `F_y`, and local round `18` joins the final round.
- On the extra fiber `I = {306, …, 314}` together with `315`, place the trivial `(10, 9, 8)` design: `(I \ {306 + a}) ∪ {315}` completes the `a`-th partial round missing `I` (`a = 0, …, 8`), and `I` itself joins the 17 local round-18 fillings to form the 316th round (missing `315`).

The complete schedule has **316 rounds** of **35 groups**, **11,060 distinct groups** (simple), and **49,770 unordered pairs** each counted exactly 8 times, with each of the 316 players absent in exactly one round.

## Scope and credit

The frame formulation of type `18^17 9^1` over `F9 × D34` and the first solver were written by GPT sessions. A Gemini session improved the solver and found the starter in `sol316.json`. A GPT session corrected the proof to use left cosets. A Claude session then rebuilt the schedule from this description with its own program and checked every round and every pair. Verifying the design needs only `sol316.json` and `build316.py`, not the search. This is a single finite existence certificate, with no team conditions inside a group, no general theorem, no verification by a proof assistant and no claim of priority.
