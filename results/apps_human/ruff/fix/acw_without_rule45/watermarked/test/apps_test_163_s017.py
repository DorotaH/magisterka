n, k = list(map(int, input().split()))
s = input()
g = s.index("G")
t = s.index("T")
if (t < g):
  g, t = t, g
if (t - g) % k or "#" in s[g + k:t:k]:
  print("NO")
else:
  print("YES")
