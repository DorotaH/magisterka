import math

num1, num2, target = list(map(int, input().split()))

number = math.gcd(num1, num2)

table = [j for j in range(1, 1 + number) if number % j == 0]
list.sort(table, reverse=True)

print((table[target - 1]))
