t = int(input())
for case_num in range(0, t):
    n, k = list(map(int, input().split(" ")))
    l, r = 1, n - 1
    while r >= l:
        mid = (l + r) // 2
        num = mid * (1 + mid) // 2
        if k <= num:
            r = mid - 1
        else:
            l = mid + 1
    num, ans = l * (l + 1) // 2, ["a" for i in range(n)]
    ans[-l - 1] = "b"
    rest = l - num + k
    ans[-rest] = "b"
    print("".join(ans))
