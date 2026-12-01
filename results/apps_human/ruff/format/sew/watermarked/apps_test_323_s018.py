import math

string = input()
numbers = string.split(" ")
a, b = int(numbers[0]), int(numbers[1])
print(math.factorial(min([a, b])))
