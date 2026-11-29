from sys import stdin

tt = int(stdin.readline())

for _ in range(tt):
    # don't

    n, k = map(int, stdin.readline().split())
    l1, r1 = map(int, stdin.readline().split())
    l2, r2 = map(int, stdin.readline().split())

    ans = float("inf")
    if r2 <= l1 or l2 >= r1:
        for usenum in range(1, 1 + n):
            if max(abs(l1 - r2), abs(l2 - r1)) * usenum >= k:
                ans = min(ans, usenum * min(abs(l1 - r2), abs(l2 - r1)) + k)
            else:
                rem = k - max(abs(l1 - r2), abs(l2 - r1)) * usenum
                ans = min(
                    ans,
                    usenum * min(abs(l1 - r2), abs(l2 - r1))
                    + max(abs(l1 - r2), abs(l2 - r1)) * usenum
                    + 2 * rem,
                )
        print(ans)

    else:
        over = min(r1 - l1, r2 - l2, r1 - l2, r2 - l1)
        usenum = n

        if over * usenum >= k:
            print(0)
            continue
        k -= over * usenum
        useable = max(r1 - l1, r2 - l2, r1 - l2, r2 - l1) - over

        if useable * usenum >= k:
            print(k)
            continue
        else:
            rem = k - useable * usenum
            print(useable * usenum + 2 * rem)
