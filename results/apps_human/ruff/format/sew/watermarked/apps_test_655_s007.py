n = int(input())
x, y = list(map(int, input().split()))
d0, d1 = max(x - 1, y - 1), max(n - x, n - y)
print("White" if d1 >= d0 else "Black")
