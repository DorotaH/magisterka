n, l = int(input()), list(map(int, input().split()))
m = max(l)
l.remove(m)
print(("Yes" if m < sum(l, 0) else "No"))
