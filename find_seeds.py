#!/usr/bin/env python3
"""Search for seeds: a level n and an interval J of x such that every x in J has exactly m
admissible digit prefixes of length n, all with the same partial sum, and the common
remainder interval I = 2^n (J - sum) is long (>= n/64). The shipped seed for m = 15 came from a
separate run with n0 = 66.
Coordinates are doubled (Y = 2*remainder) so that everything is an integer."""
import random, sys, json

def run(m, seed, n0=64, maxn=10**6):
    r = random.Random(seed)
    n = n0
    lo = 2 * (n0 // 4); hi = lo + 8          # reference remainder interval, doubled
    C = 0                                     # reference partial sum: y = 2^n x - C
    cls = {0: 1}                              # offset D (class value = Y - D) -> number of words
    while n < maxn:
        tot = sum(cls.values())
        hits = [D for D in cls if lo - D < n + 3 and hi - D > n + 1]   # classes meeting the window
        split = None
        if hits:
            cand = [D for D in hits if cls[D] <= m - tot]
            if cand:
                split = r.choice(cand)
                lo = max(lo, n + 1 + split); hi = min(hi, n + 3 + split)
            else:
                pieces = [(lo, hi)]
                for D in hits:
                    a, b = n + 1 + D, n + 3 + D
                    q = []
                    for l, h in pieces:
                        if h <= a or l >= b: q.append((l, h)); continue
                        if l < a: q.append((l, a))
                        if h > b: q.append((b, h))
                    pieces = q
                if not pieces: return None
                lo, hi = max(pieces, key=lambda p: p[1] - p[0])
        if split is None and tot == m and len(cls) == 1 and n >= 4096 and (hi - lo) * 32 >= n:
            D = next(iter(cls))
            y_lo, y_hi = lo - D, hi - D       # doubled remainder of the common class
            assert D % 2 == 0
            return dict(m=m, seed=seed, n=n, ylo2=y_lo + 1, yhi2=y_hi - 1,   # strictly inside
                        C=hex(C + D // 2))
        new = {}
        for D, k in cls.items():
            if D == split:
                digits = (0, 1)
            else:
                assert hi - D <= n + 1 or lo - D >= n + 3
                digits = (0,) if hi - D <= n + 1 else (1,)
            for d in digits:
                D2 = 2 * D + d * 2 * (n + 1)
                new[D2] = new.get(D2, 0) + k
        lo *= 2; hi *= 2; C *= 2; n += 1
        b = min(new)                          # move the reference to the smallest offset
        lo -= b; hi -= b; C += b // 2
        cls = {D - b: k for D, k in new.items()}
    return None

if __name__ == "__main__":
    out = open("seeds.jsonl", "a")
    for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        for s in range(400):
            res = run(m, s, maxn=60000)
            if res: break
        if res:
            out.write(json.dumps(res) + "\n"); out.flush()
        print(m, res and (res["seed"], res["n"], res["yhi2"] - res["ylo2"]), flush=True)
