n, m = map(int, input().split())
asd = 10 ** 9
for _ in range(n):
    a, b = map(int, input().split())
    asd = min(asd, a / b)
print(asd * m)
