n, m = map(int, input().split())
total = sum(list(map(int, input().split())), 0)

if not n - total >= 0:
    print("-1")
else:
    print(n - total)
