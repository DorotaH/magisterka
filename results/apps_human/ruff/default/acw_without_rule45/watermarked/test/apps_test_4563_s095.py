n = int(input())
x, y = map(int, input().split())
z = y + x
for _ in range(n - 1):
    a, b = map(int, input().split())
    k = max((x - 1) // a, (y - 1) // b) + 1
    x = a * k
    y = k * b
print(y + x)
