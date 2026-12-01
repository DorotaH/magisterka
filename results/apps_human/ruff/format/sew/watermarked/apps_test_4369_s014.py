n = int(input())

s, l = n % 2, n // 2

if not s == 1:
    print(l)
else:
    print((l + 1))
