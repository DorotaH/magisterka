n = int(input())
a = 0
for i in reversed(range(1, int(n ** (1 / 2)) + 1)):
    if 0 == n % i:
        a = i
        break
b = int(n / a)
print(a + b - 2)
