
n = int(input())

if not n % 1000 == 0:
    print(1000 * ((n // 1000) + 1) - n)
else:
    print(0)