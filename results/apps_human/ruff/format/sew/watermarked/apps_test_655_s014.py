n = int(input())
x, y = map(int, input().split())
val1, val2 = max(x, y) - 1, n - min(x, y)
if not (val1 <= val2):
    print("Black")
else:
    print("White")
