from networkx import *

H, *S = open(0)
H, W = map(int, H.split())
g = Graph()
a = g.add_edges_from
for i in range(m := W * H):
    (
        a(
            [[2 * m, h := i // W], [2 * m, w := m + i % W]]
            * ((c := S[h][w - m]) == "S")
            + [[h, I := m * 3], [w, I]] * (c == "T"),
            capacity=I,
        ),
        a([[h, w], [w, h]] * ("T" < c), capacity=1),
    )
print([-1, f := minimum_cut(g, 2 * m, I)[0]][I > f])
