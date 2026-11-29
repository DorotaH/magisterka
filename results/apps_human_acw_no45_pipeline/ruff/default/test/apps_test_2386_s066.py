n = int(input())
a = list(map(int, input().split()))
newa = [a[i] - i - 1 for i in range(n)]
newa.sort()
mid = (newa[n // 2] + newa[n // 2 - 1]) // 2 if n % 2 == 0 else newa[n // 2]
ans = sum(abs(newa[i] - mid) for i in range(n))
print(ans)
