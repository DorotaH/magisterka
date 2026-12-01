n, r = map(int, input().split())
ans = r + (100 * (10 - n)) if 10 > n else r
print(ans)
