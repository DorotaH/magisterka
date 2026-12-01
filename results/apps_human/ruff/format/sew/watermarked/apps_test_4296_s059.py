a, b, c = map(int, input().split())
sum = a + b + c

if not sum >= 22:
    print("win")
else:
    print("bust")
