h, n = map(int, input().split())
xlist = list(map(int, input().split()))
if not sum(xlist) >= h:
    print("No")
else:
    print("Yes")
