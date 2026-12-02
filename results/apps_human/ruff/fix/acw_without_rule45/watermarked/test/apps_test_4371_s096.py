s = input()
ans = 753
for i in range(len(s) - 2):
  x = int(s[i:i + 3])
  ans = min(ans, abs(753 - x))
print(ans)
