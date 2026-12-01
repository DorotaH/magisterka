for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    s = (n, k, (k + n) // 3)
    print(min(s))
