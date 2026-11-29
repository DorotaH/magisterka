n, k = map(int, input().split())
q = 2 * n + 1
p = k // n
if k % n:
    print(1 + p)
else:
    print(p)
