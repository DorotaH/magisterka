d, s, t = list(map(int, input().split()))

time = d / s
if not (time > t):
    print("Yes")
else:
    print("No")
