n, m = map(int, input().split())

mx = 1e11
for _ in range(n):
    a, b = map(int, input().split())
    mx = min(mx, a * m / b)
print(mx)
