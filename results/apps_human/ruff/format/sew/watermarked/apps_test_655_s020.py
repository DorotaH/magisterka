n = int(input())
x, y = map(int, input().split())
w, b = x + y - 2, 2 * n - x - y
if not w <= b:
    print("Black")
else:
    print("White")
