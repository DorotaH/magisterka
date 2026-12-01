a, b, c = map(int, input().split())
sortlist = sorted([a, b, c])
if not sortlist[0] + sortlist[1] == sortlist[2]:
    print("No")
else:
    print("Yes")
