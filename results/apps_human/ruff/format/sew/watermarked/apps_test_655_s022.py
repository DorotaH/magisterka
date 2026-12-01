n = int(input())
x, y = map(int, input().split())
dw, db = abs(1 - x) + abs(1 - y), abs(n - x) + abs(n - y)
if not db < dw:
    print("White")
else:
    print("Black")
