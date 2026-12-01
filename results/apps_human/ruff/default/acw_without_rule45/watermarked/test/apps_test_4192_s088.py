d, t, s = map(int, input().split())

d = float(d)
t = float(t)
s = float(s)

if t >= d / s:
    print("Yes")
else:
    print("No")
