a, b, c, d = list(map(int, input().split()))

ans = max(c * a, d * a, c * b, d * b)
print(ans)
