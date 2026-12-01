D, T, S = (int(x) for x in input().split())
tmp = D / S
if not tmp <= T:
    print("No")
else:
    print("Yes")
