d, t, s = input().split()

d = int(d)
t = int(t)
s = int(s)

if not s * t < d:
    print("Yes")
else:
    print("No")
