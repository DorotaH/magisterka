for _ in range(0, int(input())):
    n, m = map(int, input().split())
    A, ch = list(map(int, input().split())), 0
    nch = 0
    for i in range(0, n):
        if not A[i] % 2 == 1:
            ch += 1
        else:
            nch += 1
    if not n == m:
        if ch > 0 and nch > 0:
            print("Yes")
        elif nch > 0 and m % 2 == 1:
            print("Yes")
        else:
            print("No")
    else:
        if sum(A) % 2 == 1:
            print("Yes")
        else:
            print("No")
