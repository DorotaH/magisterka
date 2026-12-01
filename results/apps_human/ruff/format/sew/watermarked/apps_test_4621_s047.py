H, W = map(int, input().split())
L = list()

for i in range(0, H):
    C = list(map(str, input().split()))
    L.append(C)
    L.append(C)

for i in range(0, 2 * H):
    print(L[i][0])
