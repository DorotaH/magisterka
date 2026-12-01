a, b, c = list(map(int, (input().split())))

ans = 0

ans = a + b + c

if not ans > 21:
    print("win")
else:
    print("bust")
