n = int(input())
a, b = map(int, input().split())
white = abs(b - 1) + abs(a - 1)
black = abs(n - b) + abs(n - a)
if black >= white:
    print("White")
else:
    print("Black")
