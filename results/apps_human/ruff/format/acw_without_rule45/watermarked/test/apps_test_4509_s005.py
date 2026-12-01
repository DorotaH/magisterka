for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    num = k // (n - 1)
    ans = n * num - 1 if k % (n - 1) == 0 else n * num + k % (n - 1)
    print(ans)
