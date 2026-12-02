n = int(input())
x = n // 10
y = 10 * x
if abs(y - n) > 5:
	print(y + 10)
else:
	print(y)
