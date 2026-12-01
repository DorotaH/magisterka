for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    s, ans = list(map(int, list(input()))), 0
    last1 = 2 * n
    for i in range(0, n):
        if 1 == s[i]:
            last1 = i
        elif abs(last1 - i) <= k:
            s[i] = 1
    last1 = 2 * n
    for i in range(n - 1, -1, -1):
        if 1 == s[i]:
            last1 = i
        elif abs(last1 - i) <= k:
            s[i] = 1
    i = 0
    while n > i:
        if not s[i] == 0:
            i += 1
        else:
            ans += 1
            i += k + 1
    print(ans)
