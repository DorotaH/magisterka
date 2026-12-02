a, b, c = list(map(int, input().split()))

ans = "NO"
for i in range(1 + b):
  for j in range(a + 1):
    if i * a == b * j + c:
      ans = "YES"
      break
      
print(ans)
