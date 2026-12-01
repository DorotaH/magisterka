a = sorted(list(map(int, input().split())))
if not sum(a[:2]) == a[2]:
    print("No")
else:
    print("Yes")
