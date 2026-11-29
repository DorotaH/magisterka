N = int(input())
a, b = 1, 1
for _ in range(N):
    x, y = map(int, input().split())
    n = max((a + x - 1) // x, (y + b - 1) // y)
    a = x * n
    b = y * n
print(a + b)
