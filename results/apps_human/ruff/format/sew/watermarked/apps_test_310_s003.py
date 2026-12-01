n, k = list(map(int, input().split()))
h = k // n
if h * n < k:
    h = h + 1
print(h)
