a = list(map(int, input().split()))
a.sort()

ans = sum(a[i] - a[i - 1] for i in range(1, len(a)))
print(ans)
