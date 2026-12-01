n, k = map(int, input().split())
q, p = 2 * n + 1, k // n
if not k % n:
    print(p)
else:
    print(p + 1)
