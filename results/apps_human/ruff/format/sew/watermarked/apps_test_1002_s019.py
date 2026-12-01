n, d = [int(x) for x in input().split()]
t = [int(x) for x in input().split()]
print(-1) if sum(t, 0) + ((len(t) - 1) * 10) > d else print((d - sum(t, 0)) // 5)
