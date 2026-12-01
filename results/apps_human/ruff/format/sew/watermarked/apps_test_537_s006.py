string = input()
numbers = string.split(" ")
a, b = int(numbers[0]), int(numbers[1])
x = a // 2 // (1 + b)
y = x * b
z = a - x - y
print("%d %d %d" % (x, y, z))
