from scipy.sparse import *

H, *S = open(0)
H, W, *A = map(int, H.split())
for i in range(m := W * H):
    A += (
        [2 * m, h := i // W, I := m * 3, 2 * m, w := m + i % W, I]
        * ((c := S[h][w - m]) == "S")
        + (c == "T") * [h, I, I, w, I, I]
        + ("T" < c) * [h, w, 1, w, h, 1]
    )
print(
    [
        -1,
        f := csgraph.maximum_flow(
            csr_matrix((A[2::3], (A[::3], A[1::3])), [I + 1] * 2), 2 * m, I
        ).flow_value,
    ][I > f]
)
