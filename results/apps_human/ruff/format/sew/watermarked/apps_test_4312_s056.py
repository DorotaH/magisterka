a, b, c, d = map(int, input().split())
if not (a + d - 1) // d >= (c + b - 1) // b:
    print("No")
else:
    print("Yes")
