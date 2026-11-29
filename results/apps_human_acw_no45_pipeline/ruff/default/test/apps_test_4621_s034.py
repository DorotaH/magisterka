H, W = map(int, input().split())
C = [input() for _ in range(H)]

ans = ["" for _ in range(2 * H)]

for i in range(H):
    for j in range(W):
        ans[i * 2] += C[i][j]
        ans[i * 2 + 1] += C[i][j]
for i in range(2 * H):
    print(ans[i])
