n = int(input())
a = b = 1
for i in range(n):
    x, y = map(int, input().split())
    m = max(1 + int((a - 1) // x), 1 + int((b - 1) // y))
    a, b = m * x, m * y
print(a + b)
