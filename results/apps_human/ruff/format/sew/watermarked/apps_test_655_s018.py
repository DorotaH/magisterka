n = int(input())
x, y = map(int, input().split())
d1, d2 = max(x - 1, y - 1), max(n - x, n - y)
if not d1 <= d2:
    print("Black")
else:
    print("White")
