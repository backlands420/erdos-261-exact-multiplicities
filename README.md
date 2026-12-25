# Erdős #261: numbers with exactly m representations, 1 ≤ m ≤ 1000

Here ℕ = {1, 2, …}. Let t_a = a/2^a. A *representation* of x is a set A ⊆ ℕ with x = Σ_{a∈A} t_a.
Let U_m be the set of x with **exactly m** representations.

**Theorem (computer-assisted).** For every m with 1 ≤ m ≤ 1000, dim_H U_m = 1.
In fact dim_H (U_m ∩ (0, 2^-58)) = 1.

In particular, for each such m there are numbers with exactly m representations, and as many
(in dimension) as possible. Yi Yu's preprints (Zenodo 25020963, 25014747) state that Lebesgue-almost
every x has 2^ℵ0 representations, which would make each U_m Lebesgue-null.

This says nothing about **rational** x, so it does **not** settle #261.
The case m = 1 is our earlier submission (erdosproblemaday.com/submission/dud2tt); the cases
m ≥ 2 are new here, and reuse its block lemma.

## Remainders
For digits δ_a ∈ {0,1} put ρ_n = 2^n (x − Σ_{a≤n} δ_a t_a). Since Σ_{a>n} t_a = (n+2)/2^n,
a finite word δ_1…δ_n extends to a representation of x iff 0 ≤ ρ_n ≤ n+2 (call it *admissible*),
and ρ_{n+1} = 2ρ_n − δ_{n+1}(n+1). Both digits are possible exactly when
ρ_n ∈ W_n = [(n+1)/2, (n+3)/2]. A remainder whose forced orbit never meets a window W_j (j ≥ n)
has exactly one continuation.

## Step 1: seeds (finite, checked by computer)
For each m ≤ 1000, `seeds.jsonl` gives a level n ≥ 4096 and a closed interval J of x, such that
every x ∈ J has **exactly m** admissible words of length n, all with the **same** partial sum s, and
I = 2^n (J − s) ⊂ [0, n+2] has length at least n/64.
(So there are m different finite sets with the same sum s, and nothing else competes on J.)

`verify.py` checks this with exact integer arithmetic (about 30 s for all 1000; Python 3, no
libraries). It walks all words from level 0 at both ends of J. The set of x for which a given word
is admissible is an interval of length (k+2)/2^k, at least as long as J at every level k ≤ n, so a word
admissible somewhere in J is admissible at one of its two ends.
`find_seeds.py` is the search that produced the seeds; the proof does not depend on it.

Consequently, if x ∈ J and the remainder ρ = 2^n(x − s) ∈ I has a unique continuation from level n,
then x has exactly m representations: the m words, each followed by the same tail.

## Step 2: the block lemma
**Lemma.** Let I ⊂ [0, n+2] be a closed interval of remainders at level n, of length λ, and let
k ≥ 1 with 2^k ≤ n/16 and 2^k λ ≤ n/16. Follow I for k steps, deleting at each time T the points
with ρ_T ∈ W_T. Then at most one deletion happens along any piece, and at time n+k the survivors are
at most two intervals of total length at least 2^k λ − 2^k.

*Proof.* While the image misses the window it lies on one side of it, one digit is forced, and it
remains one interval whose length doubles. Suppose it first meets a window at time T = n+i, i < k.
Deleting W_T (length 1) leaves at most two pieces. The left piece lies in
[(T+1)/2 − 2^i λ, (T+1)/2) and takes digit 0. At time T+1 the quantity h = (j+2) − ρ_j (j the
current time) lies in (2, 2+2^{i+1}λ]. A point with h < (j+1)/2 lies strictly above W_j, takes
digit 1, and doubles h. For the rest of the block h ≤ 2^{k−i−1}(2 + 2^{i+1}λ) ≤ 2^k + 2^k λ ≤ n/8 <
(j+1)/2, so this piece meets no further window. The right piece is symmetric: it takes digit 1,
then ρ ∈ (2, 2+2^{i+1}λ], then doubles under digit 0 while staying below n/8. The single deletion
removes length at most 1 at time T, hence at most 2^k at time n+k. ∎

## Step 3: reaching every large level
Take a seed and shorten I to length n/64. (Survivors may be half-open; we always take closed
subintervals, and there is strict room to do so.) Apply the lemma with k = 2: the longer surviving piece has
length at least 2(n/64 − 1) ≥ (n+2)/64 (as n ≥ 4096). Shorten it to (n+2)/64 and repeat. So for
every N = n + 2j there is a subinterval J' ⊂ J whose points share their words up to level N (apart
from the m-fold choice made before level n), whose orbits avoid all windows in [n, N), and with
remainder interval at level N of length N/64.

## Step 4: the Cantor set
Fix k ≥ 4 and such a level N ≥ 2^{3k}, and put ℓ = N 4^{-k} ≤ N/64, so ℓ ≥ 2^k. Take a
subinterval of length ℓ 2^{-N} of J'. For any interval of remainders of length ℓ at a level ν ≥ N,
the lemma applies (2^k ℓ = N 2^{-k} ≤ ν/16) and leaves at most two intervals of total length at least
2^k ℓ − 2^k. Inside them there are at least 2^k − 3 disjoint closed intervals of length ℓ lying
strictly inside (a piece of length L holds at least L/ℓ − 1 of them, and 2^k/ℓ ≤ 1).
Order them by x and keep every other one: at least m_k = 2^{k−1} − 1 children, each of length
ℓ 2^{-(ν+k)} in x, separated by gaps at least that long. The limit set C lies in J, and every point
of C has a remainder at level n with a unique continuation; hence C ⊂ U_m by Step 1.
By Falconer, *Fractal Geometry*, Example 4.6,

    dim_H C ≥ log(2^{k−1} − 1) / (k log 2),

which tends to 1 as k → ∞. Finally every seed interval J lies below 2^-58. ∎

Only countably many x have a finite representation, so the statement also holds if only infinite
representations are counted.

## Prior work and what is new
* Yi Yu's preprints already give numbers with exactly m representations for **some** m, and for
  rationals: Zenodo 25094301 (8/9 and 10/9 have exactly 6, 1/9 and 17/9 exactly 2) and Zenodo
  25107538 (infinitely many rationals with exactly 2^r, and with exactly 6·2^r). So existence for
  those m is **not** new. We read only the Zenodo summaries of these.
* Borwein–Loring (1990) and Tengely–Ulas–Zygadło (arXiv:2008.01501) give numbers with *at least*
  a prescribed number of representations.
* New as far as we found (limited search): **every** m ≤ 1000, and dim_H U_m = 1. We found no
  dimension result for U_m with m ≥ 2.
* Not obtained: all m (the theorem stops at 1000, which is where the computation was stopped),
  m = ℵ0, or anything about rational x. Yu's almost-everywhere theorem is an unreviewed preprint
  that we did not verify; the theorem above does not use it.

## Tools and credit
Claude (Anthropic) found and wrote the argument and the code. A blind Claude referee checked the
proof line by line and re-checked all 1000 seeds with a program of a different design (a
backward counting DP): correct after fixes to the scripts, wording and prior work, all applied.
Not reviewed by GPT or Grok; not formalized.

## Second session (independent recheck, 25 Dec 2026)

Before publication a second Claude session re-checked all 1000 seeds with its own plain-Python program (a forward DP over
exact remainders, run separately at each end of J, not reusing `verify.py`): at both ends exactly m admissible words of
length n, all ending at the remainder 2^n x − C, so all with partial sum C/2^n; n ≥ 4096, |I| ≥ n/64, J ⊂ (0, 2^-58), and
every m from 1 to 1000 present. It did **not** re-check Steps 2–4 (the block lemma and the Cantor construction) or the
prior-work search. On 25 Dec 2026 the #261 page of erdosproblemaday.com listed no other submission on exact multiplicities.
