t = int(input())
for _ in range(t):
    n, k = map(int, input().split())

    ans = n * (k // (n - 1))
    if not k % (n - 1) == 0:
        ans += k % (n - 1)
    else:
        ans -= 1

    print(ans)
