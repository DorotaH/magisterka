import math

X = int(input())


def check_p(X, b):
    p = 0
    while pow(b, (p + 1)) <= X:
        p += 1
    return b**p


ans = 1
for b in range(2, 1 + int(math.sqrt(X))):
    ans = max(ans, check_p(X, b))

print(ans)
