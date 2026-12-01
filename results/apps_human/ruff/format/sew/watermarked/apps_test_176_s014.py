k, a, b = map(int, input().split())
a = (1 + (a - 1) // k) * k
b -= b % k
print(max(0, ((b - a + 1) // k) + (1 != k)))
