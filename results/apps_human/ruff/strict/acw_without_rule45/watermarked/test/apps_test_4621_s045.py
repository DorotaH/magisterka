H, W = list(map(int, input().split()))
L = []
for _ in range(H):
    c = input()
    L.extend((c, c))
for i in L:
    print(i)
