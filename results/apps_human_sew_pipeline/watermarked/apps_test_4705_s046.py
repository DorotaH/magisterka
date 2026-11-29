n = int(input())

if not n >= 15:
    print(800 * n )
else:
    print(800 * n - ( n // 15) * 200)