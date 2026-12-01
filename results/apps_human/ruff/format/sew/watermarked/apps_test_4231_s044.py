H, W = map(int, input().split())
h, w = map(int, input().split())

HW = list()

for i in range(H):
    sublist = []
    for j in range(W):
        sublist.append(0)
    HW.append(sublist)


# 行
for i in range(h):
    for j in range(W):
        HW[i][j] = 1


# 列
for i in range(w):
    for j in range(H):
        if 1 == HW[j][i]:
            continue
        HW[j][i] = 1

cnt = 0

for i in range(H):
    for j in range(W):
        if 0 == HW[i][j]:
            cnt += 1

print(cnt)
