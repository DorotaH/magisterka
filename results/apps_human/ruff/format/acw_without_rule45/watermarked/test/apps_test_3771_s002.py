from networkx import *

H, *S = open(0)
H, W = map(int, H.split())
g = Graph()
for i in range(m := W * H):
    g.add_weighted_edges_from(
        [[2 * m, h := i // W, I := m * 3], [2 * m, w := m + i % W, I]]
        * ((c := S[h][w - m]) == "S")
        + (c == "T") * [[h, I, I], [w, I, I]]
        + [[h, w, 1], [w, h, 1]] * ("T" < c)
    )
print([-1, f := minimum_cut(g, 2 * m, I, "weight")[0]][I > f])
