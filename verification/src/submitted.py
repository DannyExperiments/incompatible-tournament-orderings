"""Complete finite certificate, standard-library Python 3, no inputs."""
from itertools import combinations
from functools import lru_cache

P = (0, 2, 10, 3, 1, 4, 6, 9, 5, 7, 8)
V = frozenset(P)
cycle = {(i, (i+1)%5) for i in range(5)}
G = {frozenset(e) for i,j in cycle for e in ((i,j),(i,j+5),(i+5,j))}
G |= {frozenset((i+5,10)) for i in range(5)}
A = {(b,a) if frozenset((a,b)) in G else (a,b)
     for a,b in combinations(P,2)}
assert len(G) == 20 and len(A) == 55

# Build orders from the right. The vertices to the right of a new first
# vertex v that beat v (arc x->v) must occur in forward-arc order.
forbidden = {v: {(x,y) for x,y in A if (x,v) in A and (y,v) in A}
             for v in V}
counts = [0]*12
good = []
def scan(suffix, rest):
    counts[len(suffix)] += 1
    if not rest:
        good.append(suffix)
        return
    reversed_pairs = {(y,x) for x,y in combinations(suffix,2)}
    for v in sorted(rest):
        if not forbidden[v] & reversed_pairs:
            scan((v,)+suffix, rest-{v})
scan((), V)
assert good == [P]
print("Triangle-free suffix counts:", counts)
print("Unique triangle-free order:", good[0])

# An independent graph-coloring recurrence used as a check for both optima.
@lru_cache(None)
def chromatic(mask, independent):
    if not mask:
        return 0
    sub, result = mask, mask.bit_count()
    while sub:
        if sub & (mask & -mask) and independent[sub]:
            result = min(result, 1+chromatic(mask^sub, independent))
        sub = (sub-1) & mask
    return result

subsets = [tuple(v for v in sorted(V) if m>>v&1) for m in range(1<<11)]
ind_G = tuple(all(frozenset(e) not in G for e in combinations(s,2))
              for s in subsets)
acyc_T = tuple(not any(((x,y) in A and (y,z) in A and (z,x) in A) or
                       ((y,x) in A and (z,y) in A and (x,z) in A)
                       for x,y,z in combinations(s,3))
               for s in subsets)
assert chromatic(2047, ind_G) == 4
assert chromatic(2047, acyc_T) == 3
classes = ((1,0,2),(6,9,5,7,8,10),(4,3))
assert sorted(sum(classes, ())) == list(range(11))
assert all(e in A for s in classes for e in combinations(s,2))
assert {(10,4),(4,9),(9,10)} <= A
print("Backedge chromatic number: 4; dichromatic number: 3.")
print("Out-neighbors by vertex:")
for v in range(11):
    print(v, *(w for w in range(11) if (v,w) in A))
