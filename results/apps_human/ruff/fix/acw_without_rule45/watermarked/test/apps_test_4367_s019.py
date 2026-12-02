n, r = map(int, input().split())
ans = r + (100 * (10 - n)) if n < 10 else r
print(ans)
