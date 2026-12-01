n, m = list(map(int, input().split()))

if m == 1 and n == 1:
    print(1)
elif 1 == m:
    print(2)
elif n == m:
    print(n - 1)
else:
    if m - 1 < n - m:
        print(m + 1)
    else:
        print(m - 1)
