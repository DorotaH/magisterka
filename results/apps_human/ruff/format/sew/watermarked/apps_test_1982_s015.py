for i in range(int(input())):
    n, k = map(int, input().split())
    if not (k % 2) ^ (n % 2) == 0:
        print("NO")
    else:
        if n >= k**2:
            print("YES")
        else:
            print("NO")
