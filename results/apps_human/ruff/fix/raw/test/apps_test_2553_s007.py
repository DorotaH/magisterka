t = int(input())
for q in range(t):
    # n = int(input())
    n, x = list(map(int, input().split()))
    arr = list(map(int, input().split()))
    a = 0
    for i in range(n):
        if arr[i] % 2 == 1:
            a += 1
    if (a == n and x % 2 == 0) or a == 0 or (x == n and a % 2 == 0):
        print("No")
    else:
        print("Yes")

