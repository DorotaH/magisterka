t = int(input())
for _ in range(t):
    n = int(input())
    ans = sum(i * 8 * i for i in range(1, n // 2 + 1))
    print(ans)
