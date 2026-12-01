x, a, b = list(map(int, input().split()))

a_x, b_x = abs(a - x), abs(b - x)

if not a_x < b_x:
    print("B")
else:
    print("A")
