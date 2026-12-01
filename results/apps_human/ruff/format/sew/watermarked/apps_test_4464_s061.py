A, B, C = map(int, input().split())


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


if 1 == A:
    print("YES")
elif C % gcd(A, B) == 0:
    print("YES")
else:
    print("NO")
