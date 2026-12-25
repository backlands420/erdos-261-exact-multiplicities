#!/usr/bin/env python3
"""Independent check of seeds.jsonl. It does not reuse the search code.

For a seed (m, n, ylo2, yhi2, C): J = [(C + ylo2/2)/2^n, (C + yhi2/2)/2^n].
A word d_1..d_k in {0,1} is admissible for x when 0 <= 2^k (x - sum_{a<=k} d_a a/2^a) <= k+2.
We walk all words from k=0 and check, exactly, that at k=n:
  * the words admissible at the left end, at the right end, and at both, number exactly m;
  * they all have the same partial sum C/2^n;
  * yhi2 - ylo2 >= n/32 (common remainder interval of length >= n/64), n >= 4096;
  * J lies inside (0, 2^-58); and the seeds cover every m in 1..1000.
"""
import json, sys

if not __debug__:
    sys.exit("run without -O: the checks are assert statements")

def check(s):
    m, n, lo, hi, C = s["m"], s["n"], s["ylo2"], s["yhi2"], int(s["C"], 16)
    assert n >= 4096 and 0 <= lo < hi <= 2 * (n + 2) and (hi - lo) * 32 >= n
    assert 0 < 2 * C + lo and 2 * C + hi < 1 << (n - 57)        # J inside (0, 2^-58)
    P = []
    for y2 in (lo, hi):
        num = 2 * C + y2                      # x = num / 2^(n+1)
        assert 0 <= num < 1 << (n + 1)
        P.append(format(num, "0%db" % (n + 1)))
    # state per endpoint: e = floor(2^k x) - 2^k * (partial sum); remainder = e + frac
    last = [p.rfind("1") for p in P]          # frac(2^k x) > 0  iff  k < last+1
    states = {(0, 0): 1}
    for k in range(1, n + 1):
        bl, bh = P[0][k - 1] == "1", P[1][k - 1] == "1"
        fl, fh = last[0] >= k, last[1] >= k
        top_l = k + 2 - (1 if fl else 0); top_h = k + 2 - (1 if fh else 0)
        new = {}
        for (el, eh), c in states.items():
            for d in (0, k):
                a, b = 2 * el + bl - d, 2 * eh + bh - d
                ok_l, ok_h = 0 <= a <= top_l, 0 <= b <= top_h
                if not (ok_l or ok_h): continue
                key = (a if ok_l else -10**9, b if ok_h else -10**9)
                new[key] = new.get(key, 0) + c
        states = new
        assert len(states) <= 4 * m + 8
    assert len(states) == 1, states
    ((el, eh), c), = states.items()
    assert c == m and el >= 0 and eh >= 0
    # same partial sum: 2^n x - remainder = C at both ends
    fr = [int(P[i][n:], 2) for i in (0, 1)]   # last bit = half
    assert 2 * el + fr[0] == lo and 2 * eh + fr[1] == hi
    return True

if __name__ == "__main__":
    seeds = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else "seeds.jsonl")]
    ms = []
    for s in seeds:
        check(s); ms.append(s["m"])
        if s["m"] % 100 == 0: print("verified up to m =", s["m"], flush=True)
    assert sorted(ms) == list(range(1, 1001))
    print("OK: %d seeds; every m in 1..%d: %s" % (len(ms), max(ms), sorted(ms) == list(range(1, max(ms) + 1))))
