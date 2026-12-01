n = int(input())
x = n // 10
y = 10 * x
if 5 < abs(y - n):
    print(y + 10)
else:
    print(y)
