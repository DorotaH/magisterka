h, n = map(int, input().split())
lst = list(map(int, input().split()))
if not sum(lst) < h:
    print("Yes")
else:
    print("No")
