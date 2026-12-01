d, t, s = map(int, input().split())
# d=distance t=time s=speed per minute

time = d / s

if not time > t:
    print("Yes")
else:
    print("No")
