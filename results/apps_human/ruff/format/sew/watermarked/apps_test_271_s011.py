n = int(input())
x = n // 10
y = 10 * x
if not abs(y - n) > 5:
    print(y)
else:
    print(y + 10)
