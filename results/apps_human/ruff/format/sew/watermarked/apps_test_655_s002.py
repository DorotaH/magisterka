n = int(input())
a, b = map(int, input().split())
white, black = abs(a - 1) + abs(b - 1), abs(n - a) + abs(n - b)
if not white <= black:
    print("Black")
else:
    print("White")
