t = int(input())

for _ in range(t):
    n, k = list(map(int, input().split()))

    n -= k**2
    if (0 <= n) and (n % 2 == 0):
        print("YES")
    else:
        print("NO")
