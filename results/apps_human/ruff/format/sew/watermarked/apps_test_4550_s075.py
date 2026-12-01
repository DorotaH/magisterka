a = list(map(int, input().split()))
a.sort()
if not (a[0] + a[2] == a[1] or a[0] + a[1] == a[2]):
    print("No")
else:
    print("Yes")
