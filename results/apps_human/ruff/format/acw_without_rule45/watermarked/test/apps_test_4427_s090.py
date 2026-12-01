r, d, x = map(int, input().split())
ans = x
for _ in range(10):
    ans = ans * r - d
    print(ans)
