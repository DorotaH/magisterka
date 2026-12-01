n = int(input())
g = 3 * (n // 3)
if not n - g >= 1:
    print(2 * (n // 3))
else:
    print(2 * (n // 3) + 1)
