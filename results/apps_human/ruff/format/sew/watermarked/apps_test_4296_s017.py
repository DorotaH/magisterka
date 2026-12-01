a1, a2, a3 = map(int, input().split())
ans = a1 + a2 + a3
if not ans >= 22:
    print("win")
else:
    print("bust")
