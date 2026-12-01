a, b, c = [int(i) for i in input().split()]
ans = c - (a - b)
ans = max(ans, 0)
print(ans)
