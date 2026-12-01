n = int(input())
odd = sum(i % 2 != 0 for i in range(1, 1 + n))
print(odd / n)
