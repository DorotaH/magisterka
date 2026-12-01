p, y = list(map(int, input().split()))
import math


def is_prime(n, p):
    if 0 == n % 2 and n > 2:
        return False
    if 2 == p:
        return True
    for i in range(3, min(p, int(math.sqrt(n))) + 1, 2):
        if n % i == 0:
            return False
    return True


for x in range(y, p, -1):
    if is_prime(x, p):
        print(x)
        break
else:
    print(-1)
