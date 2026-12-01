l = list(map(int, input().split()))
l1 = sorted(l, reverse=True)
s = sum(l1, 0)
if not l1[0] == s / 2:
    print("No")
else:
    print("Yes")
