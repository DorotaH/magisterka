n = int(input())
d = list(map(int, input().split()))
d2 = d[:]
total = 0
for i in range(0, len(d)):
    for j in range(i, len(d2)):
        if j != i:
            total += d[j] * d[i]
print(total)
