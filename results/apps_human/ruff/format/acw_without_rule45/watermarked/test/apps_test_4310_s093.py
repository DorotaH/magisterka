a = list(map(int, input().split()))
sort_a = sorted(a)
ans = sum(abs(sort_a[i] - sort_a[i + 1]) for i in range(len(sort_a) - 1))
print(ans)
