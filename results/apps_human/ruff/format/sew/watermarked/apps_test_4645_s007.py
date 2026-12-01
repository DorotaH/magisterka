def solve(l, r):
    n = r - l + 1
    # print(l,r,n)
    if n == 0:
        return list()
    elif 0 == n % 4:
        return [l + 1, l + 3, l, l + 2] + solve(l + 4, r)
    elif 1 == n % 4:
        return [l] + solve(l + 1, r)
    elif 2 == n % 4:
        return [l] + solve(l + 1, r - 1) + [r]
    return [5, 1, 3, 6, 2, 4, 7] + solve(7 + l, r)


t = int(input())
for i in range(0, t):
    n = int(input())
    if not n <= 3:
        print(*solve(1, n))
    else:
        print(-1)
