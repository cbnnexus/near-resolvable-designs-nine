# Schedules for 82, 217, 325 and 892

These are the orders at t = 9, 24, 36 and 99 in [Abel (2017), Lemma 6.7 and Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf). The following are finite certificates of existence. The case of 82 is constructed directly. It requires no assumption about the general claim for odd prime powers discussed on p. 26 of that paper.

Run `python jordan82.py` and `python mixed.py` with Python 3.9 or later. Both accept `--export out` to write the full schedules as JSON arrays of rounds, each a list of groups. The data files are sol_82_jordan.json and mixed.json. The only local dependency for either script is nrb_check.py. The search programs are unnecessary for verification.

## Why development works

Suppose the blocks of a starter partition the nonzero points of a finite additive group. Translating all the blocks by each group element g gives one round missing g. For distinct points x and y, an ordered occurrence (a,b) in a starter block gives the pair (x,y) exactly when a-b = x-y. Then the unique translation is x-a. Thus the count for each ordered difference is exactly the number of times the corresponding pair meets. Counting ordered differences needs no factor of two.

## 82

Write a label from 0 to 80 in four ternary digits (u,v,w,z), most significant first. Use digitwise addition modulo 3. Point 81 is fixed under translation. The nine starting groups in sol_82_jordan.json partition labels 1 through 81. In particular, the first group consists of 81 and eight finite labels.

On deleting 81 the finite ordered differences count seven for each of the eight nonzero points of H = {(u,v,0,0)} and eight for each of the 72 points outside H. These counts sum to 632, equal to 8 times 7 plus 8 times 9 times 8. The program checks every entry of this vector. Form 81 rounds by translation, retaining 81 in the first block. Each finite point meets 81 exactly eight times. The last round consists of the nine cosets of H, which in this labeling are residue classes modulo 9. Each finite pair within one coset gains its eighth meeting. Every other finite pair already has eight.

The search used the order-three map (u,v,w,z) to (u+w,v+u,w,z). Its nilpotent part has a Jordan block of size three. There are eight fixed nonzero finite points and 24 three-cycles. Three groups are fixed setwise, containing respectively two, three and three fixed finite points plus two three-cycles each. Two more groups generate three images each under this map. This symmetry reduces the 80 nonzero differences to 16 classes up to sign and the map. Only the full difference vector is used to justify the result.

## 892

Start with the frame of type 9^11 in Abel, Lemma 4.3, p. 34. Work over GF(9) with X^2 = X+1, encoding u+vX as u+3v. Use the first block there and obtain the second by multiplying by (X,-1). Apply the five powers of (1,4) to both. Translate by (s,y) in GF(9) x Z11 to form a partial class missing fiber y.

Replace every point (a,z) by nine copies indexed by b in GF(9). In each translated block number its positions j by the nine field elements. For each t in GF(9), replace this block by nine blocks indexed by r in GF(9), taking the copy b = jt+r at position j. At a given t this covers every copy once. For any two different positions, two prescribed copies uniquely determine t and r by subtraction. Thus every original incidence of a cross-fiber pair gives exactly one for every prescribed pair of copies. This is Abel's Lemma 2.7 in explicit coordinates.

The labels of copies are 81z+9a+b. For each fixed y the 81 partial rounds are indexed by (s,t). Fill them by the 82-point schedule on that fiber together with point 891, using the round missing 9s+t locally. Combine the eleven local rounds missing the extra point into one final round. These fillings account for every pair within one fiber and every pair with 891.

## 217 and 325

Both constructions use the same reduction. In a product A x B of additive groups take a multiplier T(a,b) = (ca,db) with c of order m and d of order 2m, with d^m = -1. Here A and B are fields. Nonzero points with b = 0 have orbit length m. All others have orbit length 2m. Use the short orbits to supply the centers of short block orbits. Each such block contains a center and four pairs (a,b),(a,-b), so T^m fixes the block as a set. Each pair consumes one full point orbit over the m images. The remaining full point orbits supply one representative each to ordinary blocks with 2m images.

| v | label | c | d | m | short blocks | ordinary blocks |
|---:|---|---:|---|---:|---:|---:|
| 217 | 31a+b | 2 mod 7 | 6 mod 31 | 3 | 2 | 3 |
| 325 | 25a+b | 4 mod 13 | X^2 in GF(25) | 6 | 2 | 2 |

In GF(25) use X^2+X+2 = 0 and encode u+vX as u+5v. In mixed.json expand each block marked `fixed` under powers 0 through m-1 and each marked `moving` under powers 0 through 2m-1. The resulting 24 or 36 blocks partition the nonzero points. In both cases the program counts exactly eight copies of every nonzero ordered difference. Now translate in the product group as above.

For the search, merge each difference orbit with its negative to give a class D. A starter must contain 4|D| unordered pairs in that class. Subtract the contribution of the short blocks including all their images. The remainder must be nonnegative and divisible by 2m. Dividing by 2m gives an exact target on just the ordinary base blocks. Parallel tempering then varies their orbit assignments and representative points. This gives 21 counters for 217 and 16 for 325. The reduction does not assume that a suitable choice of blocks always exists.

## Expanded verification

| v | rounds | distinct groups | unordered pairs with count eight |
|---:|---:|---:|---:|
| 82 | 82 | 738 | 3321 |
| 217 | 217 | 5208 | 23436 |
| 325 | 325 | 11700 | 52650 |
| 892 | 892 | 88308 | 397386 |

Both programs also require simplicity and test that dropping a round and swapping points across groups in one round are detected. The designs impose no condition on teammates within a group.
