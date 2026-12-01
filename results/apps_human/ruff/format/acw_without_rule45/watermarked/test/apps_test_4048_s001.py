import math

n = int(input())
num = int(math.sqrt(n) + 1)
ans = next((i + (n // i) - 2 for i in range(1, num)[::-1] if n % i == 0), 0)
print(ans)
