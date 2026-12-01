n, l = int(input()), list(map(int, input().split()))
m = max(l)

l.pop(l.index(m))

if not m < sum(l):
    print("No")
else:
    print("Yes")
