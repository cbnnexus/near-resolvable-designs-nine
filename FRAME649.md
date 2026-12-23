# A simple near-resolvable 2-(649,9,8) design

This is t = 72 of [Abel (2017), Lemma 6.7, Table 3, p. 38](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p025.pdf#page=14). The files are sol649.json and build649.py. Run `python build649.py 649.json` with nrb_check.py present to export all rounds.

## Partial rounds

Use G = Z4 × F9 × Z17. Write X² = X+1 over F3, encode a = u+wX as u+3w, and label (k,a,y) by 153k + 17a + y. There are 17 fibers specified by y, each of size 36. Add another fiber I of 36 points labeled 612 through 647.

Let T(k,a,y) = (k,Xa,3y). Form P from the four images of short under T and the sixteen images of each moving block (including the original in each case). These 36 octads and 32 nonads partition the 576 points with y nonzero. Form four extra blocks C, each consisting of (0,a,z f(a)) for all nine a, where f in label order is (0,1,2,3,7,10,5,11,14) and z runs over 1,4,16,13 modulo 17.

The key finite identity is that the multiset of ordered differences within the blocks of P and C together has multiplicity eight at every element of G with y nonzero, zero elsewhere. Check it directly in the certificate. The total is 36×56 + 36×72 = 4608.

- Assign the 36 points of I bijectively to the octads of P, one per octad. Translate the G entries by each t in G. The resulting 612 partial rounds each miss the fiber indexed by the last coordinate of t.
- For each of the four graph blocks and each b in F9 take one round consisting of its 68 translates by all (k,b,y) as k and y vary. Since each graph covers the second coordinate once, each round partitions G and misses I.

Every starter block in P and C thereby receives all translations once. Thus a pair across two finite fibers meets eight times by the difference identity. A point of I meets each finite point eight times by translation of its octad. There are no within-fiber meetings at this stage.

## Completing the design

Each fiber lacks 36 rounds of play. Adjoin point 648 to each fiber and label the resulting 37 points locally from zero in increasing global order. In local round s take the four groups with entries s + 2^(i+4j) modulo 37, for i from 0 to 3 and j from 0 to 8. Use rounds 0 through 35 in the 36 partial rounds missing the fiber and concatenate the 18 copies of round 36 for the final round. The local designs (Abel, Lemma 2.1) supply all remaining pairs, including pairs with 648. Each player rests once.

The complete schedule has 649 rounds of 72 groups, 46,728 distinct groups and 210,276 unordered pairs each counted eight times. This finite computational certificate imposes no whist conditions.

## Finding the certificate

The four graphs need only have a T-invariant **aggregate difference multiset**. Their individual blocks need not be permuted by T. For each unordered pair of distinct graph points compare log_X of its second-coordinate difference and log_3 of its third-coordinate difference, both modulo four. Sign does not affect either residue. Cycling the latter difference through the subgroup of order four by the four choices of z covers a whole coset. If the resulting 4-by-4 count matrix before scaling is circulant, multiplying the two differences by X and 3 preserves the aggregate counts. graph404.cpp enumerated the 32,432,400 normalized injections f with f(0)=0, f(1)=1, finding 576 meeting this test with no entry above 8. The selected first solution has first row 3,2,2,2.

This allows order 16 on the finite points outside the missed fiber. Subtract the graph contributions and the short orbit from the difference targets, merge differences up to sign and T, and divide the remaining unordered pair counts by 16. Only 34 point orbits remain for four moving blocks with 19 allowed difference classes. try649.py generated the specification. The first short choice was successful with the local tabu solver. The search is unnecessary for verification.