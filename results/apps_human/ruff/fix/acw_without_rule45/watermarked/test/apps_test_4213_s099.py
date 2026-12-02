n = int(input())
num = list(map(int, input().split()))
ans = 0

for i in range(n):
  for j in range(i, n):
    num1 = abs(num[i] - num[j])
    ans = max(num1, ans)
print(ans)
