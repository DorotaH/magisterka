r, d, x = (int(i) for i in input().split())
ans = x
for _ in range(0, 10):
    ans = ans * r - d
    print(ans)
