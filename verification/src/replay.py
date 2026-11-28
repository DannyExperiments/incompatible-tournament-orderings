"""Independently enumerate admissible prefixes, tracking backedge neighbors as bit masks."""

ORDER = (0, 2, 10, 3, 1, 4, 6, 9, 5, 7, 8)

def adjacent(i, j):
    if i > j:
        i, j = j, i
    if j == 10:
        return 5 <= i < 10
    return i < 5 and (i - j) % 5 in (1, 4)

out = [sum(1 << j for j in ORDER if i != j and
           ((ORDER.index(i) < ORDER.index(j)) != adjacent(i, j))) for i in range(11)]
all_vertices = (1 << 11) - 1
counts = [0] * 12
solutions = []

def search(order, mask, neighbors):
    counts[len(order)] += 1
    if mask == all_vertices:
        solutions.append(order)
    for v in range(11):
        if mask & (1 << v):
            continue
        back = mask & out[v]
        if any(back & (1 << w) and neighbors[w] & back for w in order):
            continue
        updated = list(neighbors)
        updated[v] = back
        for w in order:
            if back & (1 << w):
                updated[w] |= 1 << v
        search(order + (v,), mask | (1 << v), updated)

search((), 0, [0] * 11)
assert solutions == [ORDER]
classes = ((1,0,2),(6,9,5,7,8,10),(4,3))
assert sorted(sum(classes, ())) == list(range(11))
assert all(out[a] & (1 << b) for group in classes for i,a in enumerate(group) for b in group[i+1:])
print("Admissible prefix counts:", counts)
print("Unique full order:", solutions[0])
print("Three forward classes verified.")
