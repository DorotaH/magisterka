a = [int(x) for x in input().split()]
if not sum(a) >= 22:
    print("win")
else:
    print("bust")
