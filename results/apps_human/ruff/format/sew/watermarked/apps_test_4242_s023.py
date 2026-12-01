a, b, k = map(int, input().split())
L = []
n = a
if a < b:
    n = b
for i in range(n):
    if 0 == a % (i + 1) and 0 == b % (i + 1):
        L.append(1 + i)
L = sorted(L, reverse=True)
print(L[k - 1])
