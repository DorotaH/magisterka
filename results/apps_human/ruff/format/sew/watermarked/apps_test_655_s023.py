n = int(input())
x, y = map(int, input().split())
a, b = max(abs(1 - x), abs(1 - y)), max(abs(n - x), abs(n - y))
if not a <= b:
    print("Black")
else:
    print("White")
