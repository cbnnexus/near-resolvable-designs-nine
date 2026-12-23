# Groups of nine with one player resting

These certificates give **simple near-resolvable 2-(v, 9, 8) designs for all 26 orders** in [Abel's Table 3, page 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14), the orders v = 9t + 1 for which that paper leaves existence open. Each schedule has v rounds. In every round one player rests and the other players split into groups of nine. Each player rests once, every pair shares a group exactly eight times, and no group occurs twice.

| Construction | Orders v | Data |
|---|---|---|
| Translation with one fixed point | 82, 136 | [82](sol_82_jordan.json), [136](starter136.json) |
| Two block orbit lengths | 217, 325 | [Mixed starters](mixed.json) |
| Frames with holes of size 9, 18, 27 or 36 | 145, 235, 298, 451, 460, 469, 559, 775, 784, 847, 955, 973 | [Frames and fillings](recipe.json) |
| Frames with extra transversal graph blocks | 568, 649, 946 | [568](sol568.json) ([notes](FRAME568.md)), [649](sol649.json) ([notes](FRAME649.md)), [946](sol946.json) ([notes](FRAME946.md)) |
| Frame with 45 holes of size 9 over F9 × F9 × Z5 | 406 | [406](sol_406_frame.json) ([notes](FRAME406.md)) |
| Frame over the nonabelian group F9 × D34 with one graph block | 316 | [316](sol316.json) ([notes](FRAME316.md)) |
| Frames with holes of size 45 or 54 | 766, 856, 865 | [Frames](recipe.json), [Morales fillings](morales.json) |
| Frame with holes of size 72 | 793 | [Frame](sol_793_frame.json) |
| Inflated frame with holes of size 81 | 892 | [Construction](jordan82.py) using the 82-point schedule |

## Reproduce the result

Use Python 3.10 or newer with the standard library. From this directory, run either command.

```sh
python verify.py
python verify.py 82 145 217 --export out
```

The first checks every schedule. The second writes three examples to `out/82.json`, `out/145.json` and `out/217.json`. Omit the orders to export all 26. The JSON arrays are nested as rounds, groups, then player numbers from 0 to v−1. Determine the resting player by the missing number in each round.

[check.py](check.py) has no construction dependencies. Its `check(v, rounds)` function rejects malformed rounds, noninteger or out-of-range labels, repeated players, incorrect byes and repeated groups. For each group it increments the 36 entries corresponding to its unordered pairs, then tests every entry of the triangular count array for equality to eight. It also runs 11 corruption tests per order through `controls`, including a swap across two groups that keeps all byes unchanged. A complete run checks **14,768 rounds, 1,162,530 groups and 5,231,385 pairs** summed across the 26 designs.

## How the constructions work

For translation in an additive group, a starter pair (a,b) maps to (x,y) exactly once if a−b = x−y, and never otherwise. Thus the ordered difference counts in the starter give the pair multiplicities after translation. [Construction notes](STARTERS.md) work through 82, 217, 325 and 892, including the use of Abel's Lemma 4.3 and inflation for 892.

For **136**, encode the finite points in lexicographic order on the direct product of three copies of Z/3 and one of Z/5. Use the automorphism taking (u,w,c,d) to (−w,u,c,2d), reducing each coordinate in its own group. Keep the three fixed blocks and take all four images of each moving block, starting with the identity. The resulting finite blocks partition the nonzero elements. Adjoin point 135 to the block of size eight and keep that point fixed through all 135 translations. The finite differences have multiplicity seven on nonzero elements of the subgroup c = d = 0 and eight elsewhere off zero. Use the fifteen cosets of that subgroup as the last round. This supplies the one missing meeting to each pair within a coset. The extra point meets each finite point through the eight finite positions of its starting group.

### A common frame construction for sixteen orders

Write v = hq + 1. Use the group H × GF(q), with H a product of cyclic groups of total size h. In [recipe.json](recipe.json) the factor sizes appear in `H_dims`. Number H in lexicographic order starting at zero and encode (a,y) by aq+y using the number of a. Field labels store polynomial coefficients in base p with the constant coefficient least significant. For extension fields the defining polynomial is listed constant term first. Use the given primitive field element z or the least positive primitive element when omitted.

1. Take the indicated automorphism of H together with multiplication by z on the field. Raise this map to the indicated power d, usually one. Apply the first (q−1)/d powers of the resulting map, beginning at zero, to each base block. For 793 use H of type (8,3,3), the map (x,u,w) ↦ (5x,w,u), q = 11, z = 2 and d = 1.
2. The resulting blocks partition all points with y nonzero. Their ordered differences cover each point with nonzero field coordinate eight times and each remaining point zero times. The builders verify these finite conditions. Translate by every (a,y). This gives hq partial rounds each missing a fiber, namely all points whose field coordinate is y. All cross-fiber pairs now have the required counts.
3. On each fiber together with the common extra point hq, place the indicated design of size h+1. In the partial round indexed by (a,y), insert the local round omitting a. Combine the local rounds omitting the extra point into one last round. This supplies the within-fiber pairs and the pairs involving the extra point, with one bye per point. The separate full check also establishes simplicity.

The filling of size 10 uses all nine-element subsets. For sizes 19, 37 and 73 use multiplicative cosets of the subgroup of order nine and translate additively (Abel, Lemma 2.1). Sizes 28, 46 and 55 use cyclic translation on h finite points with one fixed point, followed by the residue classes modulo h/9. The latter two starters come from Morales, with the finite entries already scaled by 7 modulo 45 and 5 modulo 54, respectively.

### Frames with an extra fiber and transversal graph blocks (568, 649 and 946)

For **568** (type 27^19 54^1, see [FRAME568.md](FRAME568.md)) and **649** (type 36^17 36^1, see [FRAME649.md](FRAME649.md)), take a finite group `G = K × F3² × Zq` with 19 or 17 fibers of size `9|K|` and adjoin an extra fiber `I` of size `m` (`m = 54` for 568, `m = 36` for 649). A partial class `P` partitions the elements with `y ≠ 0` into `m` octads (each extended by a distinct point of `I`) and the remaining nonads, while `m/9` transversal graph blocks `C` over `F3²` have an aggregate difference multiset invariant under a larger multiplier automorphism. Together `P ∪ C` covers every ordered difference with `y ≠ 0` exactly eight times and `y = 0` zero times. Translating `P` by all of `G` produces the partial rounds missing finite fibers, and translating each graph by `K × Zq` at each shift in `F3²` produces the `m` partial rounds missing `I`. Filling every fiber together with one shared point using verified designs of sizes 28 and 55 (for 568) or 37 (for 649) completes the schedule.

For **946** the same method uses 97 fibers of size nine, an extra fiber of size 72 and eight graphs. The multiplier has order 16. One block returns after eight steps and the other six require all sixteen. The 72 blocks of size eight each take one point from the extra fiber. The fillings have orders 10 and 73. See [the full construction](FRAME946.md).

### The last two orders (316 and 406)

For **406** the group is `F9 × F9 × Z5` and the 45 fibers are the cosets of the first factor. A multiplier of order eight develops six base blocks, one of which returns after four steps, into 44 blocks whose differences cover each element outside the subgroup eight times. Every fiber is filled with the 10-point design. See [FRAME406.md](FRAME406.md).

For **316** the group is the nonabelian `F9 × D34` of order 306. Its 17 fibers of size 18 are the left cosets of a subgroup that is not normal, so the count uses left translations and the left differences `x⁻¹y`. One graph block supplies the nine rounds that miss an extra fiber of size nine. The fillings have orders 19 and 10. See [FRAME316.md](FRAME316.md).

## Scope and sources

These are finite existence certificates. The computations impose no team conditions within a group. They make no priority claim, give no conclusion for other orders and do not require the general prime-power assertion discussed on page 26 of Abel. Verification uses exhaustive Python counts. The searches that found the starters are unnecessary to reproduce the result.

- R. Julian R. Abel, [*Existence of near resolvable (v, k, k−1) BIBDs with k in {9, 12, 16}*](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf), Australasian Journal of Combinatorics 67 (2017), 25–45. See Lemmas 2.1, 2.3, 2.7, 4.1, 4.3, 6.7 and Table 3.
- L. B. Morales, [*Constructing 1-rotational NRDFs through an optimization approach*](https://www.sciencedirect.com/science/article/pii/S0378375808002309), Journal of Statistical Planning and Inference 139 (2009), 62–68, Section 6.

**Project credit** — [Christopher Nelson](https://orcid.org/0009-0008-1359-2574), Multitude Observatory - Multipass AI LLC. The constructions, code, documentation and computational checks were produced by AI sessions using Gemini, GPT and Claude. For every order, a session of a model family other than the one that found the schedule rebuilt it from the written description with its own program and checked it directly. This repository is a public collection of certificates without external peer review.
