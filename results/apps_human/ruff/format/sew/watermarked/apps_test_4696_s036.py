a, b = (int(xx) for xx in input().split())
if not (a * b) % 2 == 0:
    print("Odd")
else:
    print("Even")
