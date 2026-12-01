n = int(input())
a = list(map(int, input().split()))

sum1 = sum(a)
sum2 = a[0]
ans = [
    1,
]
for i in range(1, n):
    if a[0] >= 2 * a[i]:
        sum2 += a[i]
        ans.append(1 + i)
if not (2 * sum2 > sum1):
    print(0)
else:
    print(len(ans))
    print(*ans)
