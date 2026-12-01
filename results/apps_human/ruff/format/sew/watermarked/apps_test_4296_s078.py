A1, A2, A3 = map(int, input().split())

t = A1 + A2 + A3

if not t >= 22:
    print("win")
else:
    print("bust")
