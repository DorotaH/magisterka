h, n = map(int, input().split())
d = list(map(int, input().split()))

if not h - sum(d) <= 0:
    print("No")
else:
    print("Yes")
