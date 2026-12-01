A1, A2, A3 = map(int, input().split())
if not A1 + A2 + A3 <= 21:
    print("bust")
else:
    print("win")
