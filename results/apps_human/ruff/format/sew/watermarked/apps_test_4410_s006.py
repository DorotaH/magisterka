tt = int(input())

for loop in range(tt):
    n, k = map(int, input().split())
    s = input()

    lis, tmp = [0] * n, [0] * n
    now = 0

    for i in range(0, n):
        if s[i] == "1":
            now += 1

            if i + k < n:
                tmp[i + k] += 1

        lis[i] += now

        now -= tmp[i]

    tmp, now = [0] * n, 0

    for i in range(n - 1, -1, -1):
        if s[i] == "1":
            now += 1

            if i - k >= 0:
                tmp[i - k] += 1

        lis[i] += now
        now -= tmp[i]

    tmp, ans = -1, 0
    for i in range(0, n):
        if tmp < 0 and 0 == lis[i]:
            ans += 1
            tmp = k

        tmp = tmp - 1

    print(ans)
