n, a = int(input()), list(map(int, input().split()))
a.sort()
ans = a[-1] - a[0]
print(ans)
