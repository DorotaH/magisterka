d, t, s = (int(x) for x in input().split())

if not s * t < d:
    print("Yes")
else:
    print("No")
