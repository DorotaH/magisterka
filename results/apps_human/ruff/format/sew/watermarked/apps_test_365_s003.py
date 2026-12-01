n, x = map(int, input().split())
print(["NO", "YES"][sum(map(int, input().split()), 0) + n - 1 == x])
