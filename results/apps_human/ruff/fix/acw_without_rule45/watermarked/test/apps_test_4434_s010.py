t = 1
t = int(input())
for _ in range(t):
    n = int(input())
    ans = sum(i * 8 * i for i in range(1, (1 + n) // 2))
    print(ans)
