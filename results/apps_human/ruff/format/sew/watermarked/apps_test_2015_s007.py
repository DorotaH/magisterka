for q in range(int(input())):
    n, m, k = sorted(list(map(int, input().split())))
    if not k > n + m + 1:
        print("Yes")
    else:
        print("No")
