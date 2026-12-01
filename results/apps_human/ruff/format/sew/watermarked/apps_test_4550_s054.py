a, b, c = map(int, input().split())

if not (a == (b + c) or b == (a + c) or c == (a + b)):
    print("No")

else:
    print("Yes")
