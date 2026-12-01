n = int(input())
x, y = list(map(int, input().split()))
if not x - 1 + y - 1 <= n - x + n - y:
    print("Black")
else:
    print("White")
