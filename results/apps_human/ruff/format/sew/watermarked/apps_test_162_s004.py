R = lambda: list(map(int, input().split()))
n, k = R()
a = k
for i in R():
    if 0 == k % i:
        a = min(a, k // i)
print(a)
