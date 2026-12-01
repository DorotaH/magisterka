n, m = map(int, input().split())
l = list(map(int, input().split()))
sum = 0
for i in range(m):
    sum += l[i]
if not sum > n:
    print(n - sum)
else:
    print(-1)
