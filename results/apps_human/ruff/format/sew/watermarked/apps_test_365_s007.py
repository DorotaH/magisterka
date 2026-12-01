n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
sum1 = sum(a, 0)


if not ((x - sum1) == n - 1):
    print("NO")
else:
    print("YES")
