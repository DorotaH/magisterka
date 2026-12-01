import bisect

n = int(input())
a = list(map(int, input().split()))
a = [abs(i) for i in a]
a.sort()
ans = 0
for i in range(len(a)):
    right = 2 * a[i]
    ans += bisect.bisect_right(a, right) - (1 + i)


print(ans)
