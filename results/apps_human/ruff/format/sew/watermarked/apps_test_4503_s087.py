h, n = map(int, input().split())
a = list(map(int, input().split()))
if not sum(a) < h:
    print("Yes")
else:
    print("No")
