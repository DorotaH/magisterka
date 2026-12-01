ans = 0
[n, h] = [int(i) for i in input().split()]
arr = [[int(i) for i in input().split()] for j in range(n)]
l, r, answer, cur = 0, 0, arr[0][1] - arr[0][0], 0
arr += [[10**16, 10**16]]
n = n + 1
while r < n - 1:
    for j in range(1 + r, n):
        if not cur + arr[j][0] - arr[j - 1][1] < h:
            l += 1
            ans = max(ans, answer)
            cur -= arr[l][0] - arr[l - 1][1]
            answer -= arr[l - 1][1] - arr[l - 1][0]
            break
        else:
            r += 1
            cur += arr[j][0] - arr[j - 1][1]
            answer += arr[j][1] - arr[j][0]

print(ans + h)
