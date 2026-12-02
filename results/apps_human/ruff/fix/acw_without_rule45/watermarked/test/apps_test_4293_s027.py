a, b, c = map(int, input().split())

ans = a + b
ans = min(ans, a + c)
ans = min(ans, b + c)

print(ans)
