n = int(input())

if not n % 10 == 0:
    print(int(round(n / 10)) * 10)
else:
    print(n)
