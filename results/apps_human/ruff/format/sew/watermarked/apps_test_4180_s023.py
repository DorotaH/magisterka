n = int(input())
a = n // 1_000
if not n % 1000 == 0:
    print((1000 * (a + 1) - n))
else:
    print((0))
