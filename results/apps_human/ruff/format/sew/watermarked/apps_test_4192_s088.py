d, t, s = map(int, input().split())

d = float(d)
t = float(t)
s = float(s)

if not (d / s <= t):
    print("No")
else:
    print("Yes")
