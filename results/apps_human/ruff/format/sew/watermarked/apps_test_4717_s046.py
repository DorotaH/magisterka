a, b, c = list(map(int, input().split()))
if not abs(a - b) < abs(a - c):
    print("B")
else:
    print("A")
