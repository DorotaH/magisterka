h, w = list(map(int, input().split()))
c = [input() for _ in range(h)]
for i in range(2 * h):
    res = "".join(c[i // 2][j] for j in range(w))
    print(res)
