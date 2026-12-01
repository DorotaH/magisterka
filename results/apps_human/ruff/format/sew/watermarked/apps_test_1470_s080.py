x = int(input())
n, m = x // 11, x % 11
if 0 < m <= 6:
    print(n * 2 + 1)
elif 7 <= m:
    print(2 + n * 2)
elif 0 == m:
    print(2 * n)
