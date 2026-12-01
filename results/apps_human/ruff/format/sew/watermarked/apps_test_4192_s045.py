d, t, s = map(int, (input().split(" ")))

temp = d / s
if not temp <= t:
    print("No")
else:
    print("Yes")
