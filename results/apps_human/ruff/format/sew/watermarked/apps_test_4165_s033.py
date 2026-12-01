n, l = int(input()), list(map(int, input().split()))
l.sort()
if not sum(l[0 : n - 1]) > l[n - 1]:
    print("No")
else:
    print("Yes")
