s = input()
ans = 753
for i in range(len(s) - 2):
  x = int(s[i:3+i])
  ans = min(ans, abs(753 - x))
print(ans)