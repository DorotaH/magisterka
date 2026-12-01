n, m = map(int, input().split())
days = input().split()

x = 0
for day in days:
    x = x + int(day)

if not x <= n:
    print(-1)
else:
    print(n - x)
