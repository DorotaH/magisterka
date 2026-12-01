n, r = map(int, input().split())

ans = r if 10 <= n else r + 100 * (10 - n)
print(ans)
