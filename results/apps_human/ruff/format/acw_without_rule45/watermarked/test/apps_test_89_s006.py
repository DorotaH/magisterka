n = int(input())
b = 2 if n % 2 == 0 else 1
s = sum(i for i in range(b, 1 + n, 2))
print(s)
