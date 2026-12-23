# A simple near-resolvable 2-(406,9,8) design

This is t = 45 of [Abel (2017), Lemma 6.7, Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14), one of the 26 possible exceptions listed there. The certificate files are `sol_406_frame.json` and `build_406.py`. Run `python build_406.py --export out` to rebuild, check and export all 406 rounds.

## Construction

Use the group `G = F9 × F9 × Z5` of order 405 under addition, where `F9 = F3[X]/(X^2 - X - 1)` encodes `u + wX` (`u, w ∈ {0, 1, 2}`) as `u + 3w ∈ {0, …, 8}`. Label `(a, b, c)` by `45a + 5b + c ∈ {0, …, 404}`. Take the subgroup `H = F9 × {0} × {0}` of order 9, the multiples of 45. Its 45 cosets are the fibers; the fiber of a label `g` is determined by `g mod 45`.

Let `ψ(a, b, c) = (Xa, Xb, 2c mod 5)` (where `X(u + wX) = w + (u + w)X` over `F3`), an automorphism of `G` of order 8 that fixes `H` as a set.

- The one block in `short` returns to itself as a set after four applications of `ψ`. Take its images under `ψ^0, …, ψ^3`.
- Each of the five blocks in `moving` has eight different images. Take its images under `ψ^0, …, ψ^7`.

These 44 starter blocks of size nine partition the 396 elements of `G \ H`. Among their 44 × 72 = 3,168 ordered differences `y − x`, every element outside `H` occurs exactly 8 times and no element of `H` occurs.

Translate the 44 starter blocks by each `t ∈ G`. This gives 405 partial rounds; the round for `t` misses exactly the fiber `H + t`. A pair `(u, v)` in different fibers is covered once for each occurrence of `v − u` as a starter difference, so exactly eight times. No pair inside a fiber is covered yet. This is a (9, 8)-frame of type `9^45`.

## Completing the design

Adjoin the point `405`. On each fiber `F` together with `405`, place the trivial `(10, 9, 8)` design: for `t ∈ F`, the block `(F \ {t}) ∪ {405}` completes the partial round for `t`, which then rests exactly player `t`. The 45 fibers themselves form the last round, which rests `405`. Inside a fiber each pair lies in the seven blocks avoiding neither point plus the fiber itself, eight in all, and `405` meets each player in eight blocks.

The complete schedule has **406 rounds** of **45 groups**, **18,270 distinct groups** (simple), and **82,215 unordered pairs** each counted exactly 8 times, with each of the 406 players absent in exactly one round.

## Scope and credit

The frame formulation over `F9 × F9 × Z5` was proposed by a GPT session. A Gemini session found the starter in `sol_406_frame.json` and wrote the builder. A Claude session then rebuilt the schedule from this description with its own program and checked every round and every pair. Verifying the design needs only `sol_406_frame.json` and `build_406.py`, not the search. This is a single finite existence certificate, with no team conditions inside a group, no general theorem, no verification by a proof assistant and no claim of priority.
