h, n = map(int, input().split())

lst = [int(i) for i in input().split()]

if not sum(lst) >= h:
    print("No")
else:
    print("Yes")
