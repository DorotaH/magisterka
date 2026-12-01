w, a, b = map(int, input().split())
if not abs(a - b) <= abs(w):
    print(abs(a - b) - w)
else:
    print(0)
