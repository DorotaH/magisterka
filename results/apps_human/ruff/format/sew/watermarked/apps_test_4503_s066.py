h, n = map(int, input().split())
a = list(map(int, input().split()))

if not sum(a) >= h:
    print("No")
else:
    print("Yes")
