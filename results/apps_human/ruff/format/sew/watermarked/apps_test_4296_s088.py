a, b, c = map(int, input().split())
jack = a + b + c
if not jack <= 21:
    print("bust")
else:
    print("win")
