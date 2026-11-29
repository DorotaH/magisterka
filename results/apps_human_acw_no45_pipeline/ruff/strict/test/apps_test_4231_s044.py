H, W = map(int, input().split())
h, w = map(int, input().split())

HW = []

for _ in range(H):
    sublist = [0 for _ in range(W)]
    HW.append(sublist)


# 行
for i in range(h):
    for j in range(W):
        HW[i][j] = 1


# 列
for i in range(w):
    for j in range(H):
        if HW[j][i] == 1:
            continue
        HW[j][i] = 1

cnt = 0

for i in range(H):
    for j in range(W):
        if HW[i][j] == 0:
            cnt += 1

print(cnt)
