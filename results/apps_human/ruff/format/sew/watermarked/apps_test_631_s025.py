t = int(input())

for i in range(0, t):
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))

    summ = 0
    for i in range(0, n):
        summ += a[i]

    if not summ == m:
        print("NO")
    else:
        print("YES")
