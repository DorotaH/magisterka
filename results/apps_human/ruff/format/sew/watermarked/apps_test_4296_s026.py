a, b, c = map(int, input().split())
all = int(a + b + c)
if not all >= 22:
    print("win")
else:
    print("bust")
