"""Self-contained builder for near-resolvable 2-(v, 9, 8) BIBDs from recipe.json.

All constructions follow one unified method:
  1. Twisted-automorphism (9, 8)-frames of type h^q over G = H x GF(q),
     where h = 9c, H is an abelian group of order h, q is a prime power, and
     psi(a, y) = (alpha(a), z^idx * y) is an automorphism of G fixing G_0 = H x {0}
     that acts freely of order m = (q - 1) / idx on G \\ G_0.
     Developing s = c * idx starter blocks of size 9 under <psi> produces a partial
     parallel class P_0 partitioning G \\ G_0 whose ordered differences cover G \\ G_0
     exactly 8 times each and G_0 exactly 0 times. Translating P_0 over G yields a
     (9, 8)-frame of type h^q.
  2. Standard frame filling (Abel 2017, Lemma 2.3 with e = 1): adjoin one infinite
     point inf and fill each hole G_y U {inf} with a verified (h + 1, 9, 8) NRB.
     For each g = (ga, gy) in G, the round missing g combines P_0 + g with the
     filling round missing ga on G_gy U {inf}. The final round missing inf combines
     the filling rounds missing inf on every G_y (y in GF(q)).

Zero external dependencies beyond Python's standard library.
"""
import json
from pathlib import Path


class FiniteField:
    """GF(p^r) represented as integers 0..p^r-1 in base p (polynomial mod irred)."""

    def __init__(self, p, r=1, irred=None):
        self.p = p
        self.r = r
        self.q = p ** r
        self.irred = irred  # [c0, c1, ..., c_{r-1}, 1] for r > 1
        self._build_tables()

    def _to_poly(self, x):
        res = []
        for _ in range(self.r):
            res.append(x % self.p)
            x //= self.p
        return res

    def _from_poly(self, poly):
        x = 0
        for c in reversed(poly):
            x = x * self.p + (c % self.p)
        return x

    def _build_tables(self):
        q, p, r = self.q, self.p, self.r
        self.add_tab = [[0] * q for _ in range(q)]
        self.sub_tab = [[0] * q for _ in range(q)]
        self.mul_tab = [[0] * q for _ in range(q)]
        if r == 1:
            for i in range(q):
                for j in range(q):
                    self.add_tab[i][j] = (i + j) % p
                    self.sub_tab[i][j] = (i - j) % p
                    self.mul_tab[i][j] = (i * j) % p
            return
        polys = [self._to_poly(i) for i in range(q)]
        for i in range(q):
            pi = polys[i]
            for j in range(q):
                pj = polys[j]
                self.add_tab[i][j] = self._from_poly([(pi[k] + pj[k]) % p for k in range(r)])
                self.sub_tab[i][j] = self._from_poly([(pi[k] - pj[k]) % p for k in range(r)])
                prod = [0] * (2 * r - 1)
                for a in range(r):
                    for b in range(r):
                        prod[a + b] = (prod[a + b] + pi[a] * pj[b]) % p
                for deg in range(2 * r - 2, r - 1, -1):
                    coeff = prod[deg]
                    if coeff:
                        for k in range(r):
                            prod[deg - r + k] = (prod[deg - r + k] - coeff * self.irred[k]) % p
                        prod[deg] = 0
                self.mul_tab[i][j] = self._from_poly(prod[:r])

    def pow(self, a, e):
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self.mul_tab[res][base]
            base = self.mul_tab[base][base]
            e >>= 1
        return res

    def primitive_element(self):
        order = self.q - 1
        divs = [d for d in range(1, order) if order % d == 0]
        for g in range(1, self.q):
            if all(self.pow(g, d) != 1 for d in divs):
                return g
        raise RuntimeError(f"No primitive element found for GF({self.q})")


def apply_alpha(tup, dims, alpha_name):
    """Apply named automorphism alpha in Aut(H) to tuple coordinates."""
    if alpha_name == "identity":
        return tup
    if alpha_name == "swap_last2":
        return tup[:-2] + (tup[-1], tup[-2])
    if alpha_name == "swap_pairs_2233":
        # (b1, b2, u, w) -> (b2, b1, w, u)
        return (tup[1], tup[0], tup[3], tup[2])
    if alpha_name == "neg0_swap_last2":
        # (d, u, w) -> (-d mod dims[0], w, u)
        return ((-tup[0]) % dims[0], tup[2], tup[1])
    if alpha_name == "mul2_0_swap_last2":
        # (d, u, w) -> (2d mod 5, w, u)
        return ((2 * tup[0]) % dims[0], tup[2], tup[1])
    if alpha_name == "cycle_last3":
        # (b, u, v, w) -> (b, v, w, u)
        return (tup[0], tup[2], tup[3], tup[1])
    raise ValueError(f"Unknown alpha_name: {alpha_name}")


def build_abelian_H(dims, alpha_name):
    """Build addition/subtraction tables and automorphism alpha on prod Z_{d_i}."""
    h = 1
    for d in dims:
        h *= d

    def encode(tup):
        x = 0
        for val, d in zip(tup, dims):
            x = x * d + val
        return x

    def decode(x):
        res = []
        for d in reversed(dims):
            res.append(x % d)
            x //= d
        return tuple(reversed(res))

    decs = [decode(i) for i in range(h)]
    add_h = [
        [encode([(a + b) % d for a, b, d in zip(decs[i], decs[j], dims)]) for j in range(h)]
        for i in range(h)
    ]
    sub_h = [
        [encode([(a - b) % d for a, b, d in zip(decs[i], decs[j], dims)]) for j in range(h)]
        for i in range(h)
    ]
    alpha_h = [encode(apply_alpha(decs[i], dims, alpha_name)) for i in range(h)]
    return h, add_h, sub_h, alpha_h


def build_filling_nrb(fill_spec):
    """Build a (v_fill, 9, 8) NRB on 0..v_fill-1 ordered so round i misses point i."""
    kind = fill_spec["kind"]
    v = fill_spec["v"]
    if kind == "trivial":
        rounds = [[[x for x in range(v) if x != i]] for i in range(v)]
    elif kind == "cyclotomic":
        # Cyclic over Z_v (prime v = 9t + 1): cosets of C_9 = <g^t mod v>
        g = fill_spec["primitive_root"]
        t = (v - 1) // 9
        c9 = sorted({pow(g, t * j, v) for j in range(9)})
        starter = [[(pow(g, r, v) * x) % v for x in c9] for r in range(t)]
        rounds = [[[(x + i) % v for x in blk] for blk in starter] for i in range(v)]
    elif kind == "one_rotational_cyclic":
        # 1-rotational over Z_{v-1} U {inf}, where inf = v - 1
        # base_blocks[0] has size 8 (pairs with inf); base_blocks[1:] have size 9
        mod = v - 1
        t = mod // 9
        inf = mod
        b0 = fill_spec["base_blocks"][0]
        rest = fill_spec["base_blocks"][1:]
        assert len(b0) == 8 and all(len(b) == 9 for b in rest)
        rounds = []
        for s in range(mod):
            rnd = [[inf] + [(x + s) % mod for x in b0]]
            for blk in rest:
                rnd.append([(x + s) % mod for x in blk])
            rounds.append(rnd)
        # Round missing inf: cosets of subgroup t * Z_mod
        rounds.append([[(c + t * j) % mod for j in range(9)] for c in range(t)])
    elif kind == "one_rotational_abelian":
        dims = tuple(fill_spec["H_dims"])
        sub_coord_zero = fill_spec["sub_zero_prefix"]
        h, add_h, _, _ = build_abelian_H(dims, "identity")
        assert h == v - 1
        inf = h
        b0 = fill_spec["base_blocks"][0]
        rest = fill_spec["base_blocks"][1:]
        assert len(b0) == 8 and all(len(b) == 9 for b in rest)
        rounds = []
        for s in range(h):
            rnd = [[inf] + [add_h[x][s] for x in b0]]
            for blk in rest:
                rnd.append([add_h[x][s] for x in blk])
            rounds.append(rnd)
        # Cosets of subgroup U where first sub_coord_zero coordinates are 0
        # Decode each element and group by prefix tuple
        def decode(x):
            res = []
            for d in reversed(dims):
                res.append(x % d)
                x //= d
            return tuple(reversed(res))
        cosets = {}
        for x in range(h):
            key = decode(x)[:sub_coord_zero]
            cosets.setdefault(key, []).append(x)
        rounds.append([sorted(c) for _, c in sorted(cosets.items())])
    else:
        raise ValueError(f"Unknown filling kind: {kind}")

    # Reorder rounds so round i misses point i (0..v-1)
    all_pts = set(range(v))
    by_bye = {}
    for rnd in rounds:
        seen = {x for blk in rnd for x in blk}
        missing = all_pts - seen
        assert len(missing) == 1, f"Filling round missing {len(missing)} points"
        by_bye[next(iter(missing))] = rnd
    return [by_bye[i] for i in range(v)]


def build_frame_P0(case_spec):
    """Build partial parallel class P0 (missing H x {0}) and algebraic tables."""
    dims = tuple(case_spec["H_dims"])
    alpha_name = case_spec["alpha"]
    p, r = case_spec["gf_p"], case_spec["gf_r"]
    irred = case_spec.get("gf_irred")
    idx_sub = case_spec.get("psi_power", 1)

    h, add_h, sub_h, alpha_h = build_abelian_H(dims, alpha_name)
    gf = FiniteField(p, r, irred)
    q = gf.q
    z = case_spec.get("gf_primitive", gf.primitive_element())
    assert (q - 1) % idx_sub == 0
    m = (q - 1) // idx_sub
    G_sz = h * q

    def psi_step(x):
        return alpha_h[x // q] * q + gf.mul_tab[z][x % q]

    gen = list(range(G_sz))
    for _ in range(idx_sub):
        gen = [psi_step(u) for u in gen]

    M = []
    cur = list(range(G_sz))
    for _ in range(m):
        M.append(cur)
        cur = [gen[u] for u in cur]
    assert cur == list(range(G_sz)), f"Multiplier order mismatch for {case_spec['case']}"

    P0 = []
    for e in range(m):
        for blk in case_spec["base_blocks"]:
            P0.append([M[e][x] for x in blk])
    return h, q, add_h, sub_h, gf, P0


def verify_frame_differences(case_spec):
    """Directly verify that P0 is a valid (9, 8)-frame starter missing H x {0}."""
    h, q, _, sub_h, gf, P0 = build_frame_P0(case_spec)
    G_sz = h * q
    flat = [x for blk in P0 for x in blk]
    if len(flat) != h * (q - 1) or len(set(flat)) != h * (q - 1):
        return False, "P0 does not partition G \\ G_0"
    if any(x % q == 0 for x in flat):
        return False, "P0 intersects hole G_0"
    dcnt = [0] * G_sz
    for blk in P0:
        if len(blk) != 9:
            return False, "Block size != 9"
        for i in range(9):
            ai, yi = blk[i] // q, blk[i] % q
            for j in range(9):
                if i == j:
                    continue
                aj, yj = blk[j] // q, blk[j] % q
                dcnt[sub_h[ai][aj] * q + gf.sub_tab[yi][yj]] += 1
    for a in range(h):
        if dcnt[a * q] != 0:
            return False, f"Same-group difference ({a}, 0) has count {dcnt[a * q]}"
        for y in range(1, q):
            if dcnt[a * q + y] != 8:
                return False, f"Cross-group difference ({a}, {y}) has count {dcnt[a * q + y]} != 8"
    return True, f"Frame ({h})^{q} OK ({len(P0)} starter blocks, {h*(q-1)} cross-group diffs == 8)"


def build_nrb_schedule(case_spec, filling_rounds_by_h):
    """Build full v-round (v, 9, 8) NRB schedule on points 0..v-1."""
    h, q, add_h, _, gf, P0 = build_frame_P0(case_spec)
    G_sz = h * q
    v = G_sz + 1
    assert v == case_spec["v"]
    fill_rounds = filling_rounds_by_h[h]
    inf_pt = G_sz

    rounds = []
    for gy in range(q):
        pt_map = [a * q + gy for a in range(h)] + [inf_pt]
        for ga in range(h):
            rnd = [
                [add_h[x // q][ga] * q + gf.add_tab[x % q][gy] for x in blk]
                for blk in P0
            ]
            for fblk in fill_rounds[ga]:
                rnd.append([pt_map[u] for u in fblk])
            rounds.append(rnd)

    final_rnd = []
    for gy in range(q):
        pt_map = [a * q + gy for a in range(h)]
        for fblk in fill_rounds[h]:
            final_rnd.append([pt_map[u] for u in fblk])
    rounds.append(final_rnd)
    return rounds


def load_recipe(path="recipe.json"):
    with open(Path(path), "r", encoding="utf-8") as f:
        return json.load(f)
