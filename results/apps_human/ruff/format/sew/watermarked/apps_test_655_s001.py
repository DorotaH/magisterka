n = int(input())
x, y = map(int, input().split())
white, black = max(x - 1, y - 1), max(n - x, n - y)
print("White" if black >= white else "Black")
