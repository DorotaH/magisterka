n = int(input())
if not n == 2:
    print(2 * (n // 3)  + (1 if n % 3 != 0 else 0))
else:
    print(1)