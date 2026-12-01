t = int(input())

for _ in range(t):
    n, k = list(map(int, input().split()))

    n -= k**2
    if not ((n >= 0) and (n % 2 == 0)):
        print("NO")
    else:
        print("YES")
