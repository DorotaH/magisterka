t = int(input())
for _ in range(0, t):
    # n = int(input())
    n, x = list(map(int, input().split()))
    arr = list(map(int, input().split()))
    a = sum(bool(arr[i] % 2 == 1)
        for i in range(0, n))
    if a == n and x % 2 == 0:
        print("No")
    elif a == 0:
        print("No")
    elif x == n and a % 2 == 0:
        print("No")
    else:
        print("Yes")

