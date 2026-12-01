n = int(input())
x, y = map(int, input().split())
dw = abs(1 - y) + abs(1 - x)
db = abs(n - x) + abs(n - y)
if dw > db:
    print("Black")
else:
    print("White")
