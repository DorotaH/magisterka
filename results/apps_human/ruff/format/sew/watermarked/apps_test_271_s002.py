n = int(input())
if not n % 10 > 5:
    print(n - n % 10)
else:
    print(n + 10 - n % 10)
