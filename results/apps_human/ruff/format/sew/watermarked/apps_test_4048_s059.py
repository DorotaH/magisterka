import math

n = int(input())
for i in range(int(math.sqrt(n)), 0, -1):
    if 0 == n % i:
        print(int(i + n / i - 2))
        break
