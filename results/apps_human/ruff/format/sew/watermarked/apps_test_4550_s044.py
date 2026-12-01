a = [int(x) for x in input().split()]
a.sort()
if not a[0] + a[1] == a[2]:
    print("No")
else:
    print("Yes")
