for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    num = k // (n - 1)
    ans = num * n - 1 if k % (n - 1) == 0 else num * n + k % (n - 1)
    print(ans)
