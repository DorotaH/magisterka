n = int(input())
x, y = map(int, input().split())
z = x + y
for i in range(n - 1):
    a, b = map(int, input().split())
    k = 1 + max((x - 1) // a, (y - 1) // b)
    x, y = k * a, k * b
print(x + y)
