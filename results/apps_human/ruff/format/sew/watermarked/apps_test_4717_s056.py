x, a, b = map(int, input().split())
if not min(abs(x - a), abs(x - b)) == abs(x - a):
    print("B")
else:
    print("A")
