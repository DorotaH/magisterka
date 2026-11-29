x, a, b = list(map(int, input().split()))

a_x = abs(a - x)
b_x = abs(b - x)

if b_x > a_x:
    print("A")
else:
    print("B")
