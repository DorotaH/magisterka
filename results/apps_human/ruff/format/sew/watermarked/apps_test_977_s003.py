import bisect

n, p = list(map(int, input().split()))
a = list(map(int, input().split()))
a.sort()
ans = list()
for x in range(0, 2001):
    temp = []
    for i in range(n):
        temp.append(i + x)
    for j in range(n - 1, -1, -1):
        id = bisect.bisect_left(temp, a[j])
        num = 1 + j - id
        if 0 == num % p or num <= 0:
            break
    else:
        ans.append(x)

ans.sort()
print(len(ans))
print(*ans)
