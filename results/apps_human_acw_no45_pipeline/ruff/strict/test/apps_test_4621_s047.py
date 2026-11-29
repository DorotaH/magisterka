H, W = map(int, input().split())
L = []

for _ in range(H):
    C = list(map(str, input().split()))
    L.extend((C, C))
for i in range(2 * H):
    print(L[i][0])
