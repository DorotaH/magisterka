n, m = map(int, input().split())
if (
    (n != 1
    and n & 1
    and (1 + n) // 2 <= m)
    or (n != 1
    and not n & 1
    and n // 2 < m)
):
    print(m - 1)
elif (n != 1 and n & 1) or n != 1:
    print(1 + m)
else:
    print(1)
