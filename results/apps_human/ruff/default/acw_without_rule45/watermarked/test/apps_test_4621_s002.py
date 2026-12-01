H, W = map(int, input().split())
lis = []

for _ in range(H):
    C = input()
    lis.extend((C, C))
for i in lis:
    print(i)
