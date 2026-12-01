dis, time, spd = map(int, input().split())

if not dis / spd <= time:
    print("No")
else:
    print("Yes")
