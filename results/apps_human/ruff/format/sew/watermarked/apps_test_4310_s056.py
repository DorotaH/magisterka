import math

a = list(map(int, input().split()))
q = []
for i in range(0, 3):
    for j in range(0, 3):
        if not j == i:
            q.append(abs(a[i] - a[j]) + abs(a[j] - a[3 - (i + j)]))
print(min(q))
