a, b, c = map(int, input().split())
d = a % b
s = set()
while d not in s:
    s.add(d)
    d = (d + a) % b
if not c in s:
    print("NO")
else:
    print("YES")
