x, a, b = map(int, input().split())
ar = abs(x - a)
br = abs(x - b)

if ar > br:
    print("B")
elif ar < br:
    print("A")
