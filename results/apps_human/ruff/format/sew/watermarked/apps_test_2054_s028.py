t = int(input())
for _ in range(t):
    a, b = list(map(int, input().split()))
    if not (max(a, b) >= 2 * min(a, b)):
        print(((a + b) // 3))
    else:
        print((min(a, b)))
