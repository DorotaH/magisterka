a, b, k = map(int, input().split())
n = a
if a < b:
    n = b
L = [i + 1 for i in range(n) if a % (i + 1) == 0 and b % (i + 1) == 0]
L = sorted(L, reverse=True)
print(L[k - 1])
