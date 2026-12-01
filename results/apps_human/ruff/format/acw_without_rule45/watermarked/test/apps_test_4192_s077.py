d, t, s = map(int, input().split())
# d=distance t=time s=speed per minute

time = d / s

if t < time:
    print("No")
else:
    print("Yes")
