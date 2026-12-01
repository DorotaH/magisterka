n = int(input())
if not n % 2 == 0:
    print(float((((n + 1) // 2) / n)))
else:
    print(1 / 2)
