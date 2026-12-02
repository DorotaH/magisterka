n, m = list(map(int, input().split(' ')))
if n == 1:
    print(1)
elif (n % 2 == 0 and n // 2 >= m) or (n % 2 != 0 and m <= (n - 1) // 2):
    print(1 + m)
else:
    print(m - 1)
