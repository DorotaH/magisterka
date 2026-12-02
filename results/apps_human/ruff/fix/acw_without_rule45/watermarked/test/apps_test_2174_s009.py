n = int(input())
a = sorted(list(map(int, input().split())))
ans = sum(abs(a[i] - i - 1) for i in range(n))
print(ans)
