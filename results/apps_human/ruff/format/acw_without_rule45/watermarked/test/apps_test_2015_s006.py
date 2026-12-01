for _ in range(int(input())):
    a, b, c = list(map(int, input().split()))
    n = a + b + c
    if max(a, b, c) > (1 + n) // 2:
        print("No")
    else:
        print("Yes")
