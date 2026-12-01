n, *l = map(int, open(0).read().split())
l.sort(reverse=True)
print("Yes" if sum(l[1:]) > l[0] else "No")
