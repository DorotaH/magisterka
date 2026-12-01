a1, a2, a3 = (int(x) for x in input().split())

if not a1 + a2 + a3 >= 22:
    print("win")
else:
    print("bust")
