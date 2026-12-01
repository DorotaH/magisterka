n = int(input())
if n % 2 == 0:
    print("0.5000000000")
elif 1 == n:
    print("1.000000000")
else:
    print((1 + n // 2) / n)
