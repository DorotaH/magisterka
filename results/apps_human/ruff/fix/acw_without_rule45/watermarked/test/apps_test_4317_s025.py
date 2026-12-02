a, b = map(int, input().split())

ans = a + b
ans = max(ans, a - b)
ans = max(ans, a * b)
  
print(ans)
