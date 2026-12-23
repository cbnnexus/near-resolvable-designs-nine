# A simple near-resolvable 2-(568,9,8) design

This is t = 63 of [Abel (2017), Lemma 6.7, Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14). Use sol568.json and build568.py. Run `python build568.py 568.json` with nrb_check.py to export all rounds.

## Construction

Use G = F3³ × Z19. Encode (k,w,u,y) as 171k+57w+19u+y. Let a = 3w+u. The 19 fibers of 27 points each are specified by y. One more fiber I of 54 points is labeled 513 through 566.

Take T(k,w,u,y) = (k,w,u+w,2y), reducing each component in its group. Form P by taking the first 18 images of each moving block then the first six of short, counting the identity each time. The 54 blocks of size eight and six of size nine partition the 486 points with y nonzero. The additional six blocks C are graphs with k=0, taking y = 2^(3i) f(a) modulo 19 for i=0 through 5 and f = (0,1,15,17,6,12,9,7,16).

Verify the combined difference identity. Over all blocks in P and C, the within-block ordered differences count eight at each element with y nonzero and zero elsewhere. There are 54×56 + 12×72 = 3888 such differences.

- Attach one distinct point of I to each block of eight in P. Translate all the G entries by each group element t in turn. Each of the 513 partial rounds misses the fiber specified by the last coordinate of t. Each point in I plays with each finite point eight times by translation.
- For each graph and each fixed pair (w,u), take all 57 translates of that graph by (k,w,u,y) as k and y vary. This is a partition of G since the graph is a transversal on the middle coordinates. This gives 54 partial rounds missing I.

All blocks of P and C receive all translations once. Thus the difference identity supplies eight meetings for every pair in distinct finite fibers. There are no within-fiber meetings yet.

Adjoin point 567 and place the indicated local near-resolvable design on each fiber plus 567. Take n = 27 or 54, label the n points locally in increasing order from zero, use the corresponding array in sol568.json, append 567 to the first block and translate finite entries modulo n. The last local round consists of residue classes modulo n/9. Use the n translated rounds to complete the n partial rounds missing this fiber, then concatenate all last local rounds. This fills within-fiber pairs and pairs with 567. The n=54 starter is from [L. B. Morales (2009), Section 6](https://www.sciencedirect.com/science/article/pii/S0378375808002309), with finite entries scaled by 5 modulo 54. The n=27 starter is from the smaller frame constructions in this project. Both are included in full.

There are 568 rounds of 63 groups, 35,784 distinct groups and 161,028 unordered pairs each counted eight times. This is a finite certificate with no team conditions.

## Search

As for 649, requiring only the combined differences of the extra graphs to be invariant under T allows a larger multiplier group. Here each nonzero difference in the two middle coordinates has nine ordered occurrences in the first graph. There are three y-differences in each of the three multiplicative cosets of the subgroup of order six in Z19*. Scaling by its elements thus gives multiplicity three throughout the corresponding 18 entries. This permits order 18 despite there being just six graphs. A short block with three triples uses three of the 27 point orbits. try568.py searches the remaining 24 slots for three blocks of eight. All existence checks can ignore the search.