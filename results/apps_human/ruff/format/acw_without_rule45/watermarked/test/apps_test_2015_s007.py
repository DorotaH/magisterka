for _ in range(int(input())):
    n, m, k = sorted(list(map(int, input().split())))
    if k > m + n + 1:
        print("No")
    else:
        print("Yes")
