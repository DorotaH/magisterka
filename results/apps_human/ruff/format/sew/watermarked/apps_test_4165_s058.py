n, l = int(input()), sorted(list(map(int, input().split())))
print("Yes" if l[-1] < sum(l[:-1], 0) else "No")
