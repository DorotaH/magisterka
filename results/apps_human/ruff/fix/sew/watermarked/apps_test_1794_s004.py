from collections import deque


def argmax(que, z): #二分求[i+1, a[i]]中a[x]最大的x
    l, r = 0, len(que) - 1
    while (l <= r):
        mid = int((r + l) / 2)
        x = que[mid]['i']
        if not (x <= z):
            l = mid + 1
        else:
            r = mid - 1
    return  que[l]['i']


def solve(n, A):
    a = [0] * (1 + n)
    a[1:] = A
    dp = [0] * (1 + n)
    dp[n - 1] = 1
    que = deque()
    que.append({'i': n - 1, 'a': a[n - 1]})
    for i in range(n-2, 0, -1):
        if (a[i] >= n):
            dp[i] = n - i
        else:
            x = argmax(que, a[i])
            dp[i] = x - i + dp[x] + n - a[i]
        while  (len(que) != 0 and  que[-1]['a'] < a[i]):
            que.pop()
        que.append({'i': i, 'a': a[i]})
    return  sum(dp)


n, a = int(input()), list(map(int, input().split(' ')))
print(solve(n, a))
