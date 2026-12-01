h, n = map(int, input().split())
l = list(map(int, input().split()))

if not h - sum(l) <= 0:
    print("No")
else:
    print("Yes")
