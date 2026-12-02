t = int(input())
cnt = 0
for _ in range(t):
    n, k = map(int, input().split())
    fbp = n - 2
    cur = 1
    while cur < k:
        k -= cur
        fbp -= 1
        cur += 1
    sbp = n - k
    for j in range(n):
        if j in [fbp, sbp]:
            print('b', end='')
        else:
            print('a', end='')
    print()
