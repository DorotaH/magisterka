n, k = list(map(int, input().split()))
s = input()
g, t = s.index("G"), s.index("T")
if t < g:
    g, t = t, g
if (t - g) % k:
    print("NO")
elif "#" in s[g + k : t : k]:
    print("NO")
else:
    print("YES")
