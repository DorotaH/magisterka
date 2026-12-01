r, d, ans = list(map(int, input().split()))
for _ in range(10):
    ans = ans * r - d
    print(ans)
