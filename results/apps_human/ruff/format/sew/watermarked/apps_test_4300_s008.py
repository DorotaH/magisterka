t = input()
d = list(map(int, input().split()))
cure = 0
for i in range(0, len(d)):
    for s in range(1 + i, len(d)):
        cure += d[s] * d[i]
print(cure)
