t = int(input())
for _ in range(t):
    n, a = int(input()), list(map(int, input().split()))
    b, used = sorted(a), [0 for i in range(2 * n + 1)]
    flg = 1
    for i in range(0, n):
        if b[i] > 1 + i * 2:
            print(-1)
            flg = 0
            break
        used[b[i]] = 1
    if 0 == flg:
        continue
    ans = []
    for i in range(0, n):
        ans.append(a[i])
        for j in range(a[i], 1 + 2 * n):
            if used[j] == 0:
                ans.append(j)
                used[j] = 1
                break
    print(*ans)
