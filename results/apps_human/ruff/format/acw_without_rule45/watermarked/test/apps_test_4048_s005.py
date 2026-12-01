n = int(input())
a = next((i for i in reversed(range(1, int(n ** (1 / 2)) + 1)) if n % i == 0), 0)
b = int(n / a)
print(a + b - 2)
