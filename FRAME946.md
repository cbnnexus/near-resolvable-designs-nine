# A simple near-resolvable 2-(946,9,8) design

This is t = 105 of [Abel (2017), Lemma 6.7, Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14). The certificate files are `sol946.json` and `build946.py`. Run `python build946.py 946.json` with `nrb_check.py` present to rebuild and export all 946 rounds.

## Construction

Use the additive group `G = F9 × Z97` of order 873. Represent `F9 = F3[X]/(X^2 - X - 1)` by encoding `a = u + wX` (`u, w ∈ {0, 1, 2}`) as `u + 3w ∈ {0, …, 8}`, and label `(a, y) ∈ G` by `97a + y`. The 97 finite fibers of size 9 are indexed by `y ∈ Z97`. Adjoin an extra fiber `I` of 72 points labeled `873` through `944`.

Let `T(a, y) = (X^2 a, 5^6 y)` modulo `97` (`X^2(u + wX) = (u + w) + (u + 2w)X`, order 4 on `F9*`; `5^6 ≡ 8 mod 97`, order 16 in `Z97*`), an automorphism of order 16. Form the partial class `P` by taking the first 8 images of `short` (an octad fixed setwise by `T^8`) and the first 16 images of each of the 6 blocks in `moving` (4 octads and 2 nonads), counting the identity in each case. These 72 octads and 32 nonads partition all `864` elements of `G` with `y ≠ 0`.

Adjoin the 8 extra transversal graph blocks `C` in `sol946.json`, given explicitly by `{(a, 5^(12i) f(a) mod 97) : a ∈ F9}` for `i = 0, …, 7` and `f = (0, 1, 59, 30, 69, 43, 57, 38, 76)` in label order of `a`.

Verify the finite combined difference identity over `P ∪ C`: every element `(a, y) ∈ G` with `y ≠ 0` occurs exactly 8 times as an ordered difference `x - z` (`x ≠ z`) within blocks of `P ∪ C`, and every element with `y = 0` occurs 0 times. The total count is `72×56 + 40×72 = 4032 + 2880 = 6912 = 864×8`.

- Assign the 72 points of `I` bijectively to the 72 octads of `P`, one per octad. Translate all finite `G`-entries by each `t ∈ G`, keeping `I` fixed. This yields 873 partial rounds, 9 missing each finite fiber `y ∈ Z97`. Every point of `I` meets every finite point 8 times by translation.
- For each of the 8 graph blocks `g ∈ C` and each `a ∈ F9`, take the 97 translates of `g` by `(a, y)` as `y` runs over `Z97`. Because each graph is a transversal on `F9`, each of the 72 resulting partial rounds partitions `G` and misses `I`.

All blocks of `P` and `C` are translated by every element of `G` exactly once, so every pair of finite points in distinct fibers meets 8 times and no within-fiber pairs occur yet.

## Completing the design

Adjoin the shared point `945`:

- On each finite fiber `F_y` of size 9 together with `945`, the trivial `(10, 9, 8)` near-resolvable design places the 9-subset `(F_y \ {t}) ∪ {945}` in the partial round indexed by `t ∈ F_y`, and `F_y` itself in the final round.
- On the extra fiber `I = {873, …, 944}` of size 72 together with `945`, place the cyclotomic `(73, 9, 8)` NRB over `Z73` (Abel Lemma 2.1, primitive root `5`): local round `s ∈ {0, …, 72}` consists of the 8 blocks `{873 + (s + 5^(i + 8j) mod 73) : j = 0, …, 8}` for `i = 0, …, 7`, where local label `72` maps to `945`. Local rounds `0` through `71` complete the 72 partial rounds missing `I`, and local round `72` joins the 97 finite fibers `F_y` to form the 946th round (missing `945`).

The complete schedule has **946 rounds** of **105 groups**, **99,330 distinct groups** (simple), and **446,985 unordered pairs** each counted exactly 8 times.
