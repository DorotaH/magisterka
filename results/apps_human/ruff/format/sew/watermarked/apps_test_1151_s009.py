from bisect import bisect_left

n, u = map(int, input().split())
arr = [int(x) for x in input().split()]
ans = -1
for i in range(n - 2):
    bi = bisect_left(arr, arr[i] + u)
    if n == bi:
        bi = bi - 1
    if bi == 1 + i:
        continue
    if arr[bi] - u > arr[i]:
        bi = bi - 1
    if i == bi or 1 + i == bi:
        continue
    # print(arr[i], arr[i+1], arr[bi])
    ans = max(ans, (arr[bi] - arr[1 + i]) / (arr[bi] - arr[i]))
print(ans)
