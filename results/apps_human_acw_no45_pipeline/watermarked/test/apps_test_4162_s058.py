N = int(input())

a = list(map(int, input().split()))

ans = sum(a[i] - 1 for i in range(N))
print(ans)
