import math

p, y = list(map(int, input().split()))


def isPrime(p, n):
    i = 2
    while i <= math.sqrt(n) and i <= p:
        if 0 == n % i:
            return False
        i += 1
    return True


i = y
ans = -1
while p < i:
    if isPrime(p, i):
        ans = i
        break
    i = i - 1

print(ans)
