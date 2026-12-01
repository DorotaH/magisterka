x, a, b = map(int, input().split())
A, B = abs(x - a), abs(x - b)

if not A <= B:
    print("B")
else:
    print("A")
