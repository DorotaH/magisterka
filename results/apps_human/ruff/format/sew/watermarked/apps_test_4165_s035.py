n, l = int(input()), list(map(int, input().split()))
l.sort()
if not l[-1] < sum(l[:-1]):
    print("No")
else:
    print("Yes")
