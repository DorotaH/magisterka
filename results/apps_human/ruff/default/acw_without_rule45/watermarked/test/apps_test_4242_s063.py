A, B, K = map(int, input().split())


def gcd(a, b):
    while 0 < b:
        temp = a % b
        a = b
        b = temp
    return a


C = gcd(A, B)
i = 1 + C
while K > 0:
    i -= 1
    if C % i == 0:
        K -= 1
print(i)
