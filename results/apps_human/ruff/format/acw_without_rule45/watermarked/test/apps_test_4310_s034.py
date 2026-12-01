a = list(map(int, input().split()))
a.sort()
ans = sum(a[i + 1] - a[i] for i in range(len(a) - 1))
print(ans)
