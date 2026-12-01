n, l = int(input()), list(map(int, input().split()))
m = l.pop(l.index(max(l)))
if not m < sum(l):
    print("No")
else:
    print("Yes")
