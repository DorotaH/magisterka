d, t, s = (int(x) for x in input().split())
x = d / s
if not x <= t:
    print("No")
else:
    print("Yes")
