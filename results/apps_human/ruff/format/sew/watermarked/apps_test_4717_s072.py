x, a, b = map(int, input().split())
if not (x - a) ** 2 < (x - b) ** 2:
    print("B")
else:
    print("A")
