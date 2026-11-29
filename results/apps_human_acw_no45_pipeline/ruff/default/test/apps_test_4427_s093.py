r, D, x0 = map(int, input().split())

ans = x0

for _ in range(10):
    ans = ans * r - D
    print(ans)
