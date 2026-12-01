h, n = map(int, input().split())
a = map(int, input().split())

if not sum(a) >= h:
    print("No")
else:
    print("Yes")
