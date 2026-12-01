H, W = map(int, input().split())
C = [input() for  i in  range(0, H)]

ans = ['' for  i in  range(0, H*2)]

for  i in  range(0, H):
    for j in range(W):
        ans[i * 2] += C[i][j]
        ans[2 * i + 1] += C[i][j]
for  i in  range(0, 2 * H):
    print(ans[i])
