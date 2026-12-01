x = int(input())
n, k = x // 11, x % 11
if k == 0:
    print(n * 2)
elif 1 <= k <= 6:
    print(1 + 2 * n)
else:
    print(2 * (n + 1))
