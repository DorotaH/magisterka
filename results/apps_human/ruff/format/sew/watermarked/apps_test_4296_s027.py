a, b, c = map(int, input().split())

if not a + b + c <= 21:
    print("bust")
else:
    print("win")
