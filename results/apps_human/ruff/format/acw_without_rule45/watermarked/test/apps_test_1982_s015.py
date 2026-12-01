for _ in range(int(input())):
    n, k = map(int, input().split())
    if (k % 2) ^ (n % 2) == 0:
        if k**2 <= n:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")
