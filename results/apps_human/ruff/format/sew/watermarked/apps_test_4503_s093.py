h, n = map(int, input().split())
a = list(map(int, input().split()))

x = sum(a, 0)

if not (h - x) <= 0:
    print("No")
else:
    print("Yes")
