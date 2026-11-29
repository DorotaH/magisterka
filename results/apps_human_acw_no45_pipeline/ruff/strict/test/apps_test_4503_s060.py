h, n = list(map(int, input().split()))
a = list(map(int, input().split()))
hitpoint = h
atack = a[:]
for e in atack:
    hitpoint -= e
    if 0 >= hitpoint:
        break
if 0 >= hitpoint:
    print("Yes")
else:
    print("No")
