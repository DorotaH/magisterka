def gcd(a, b):
    if not (b == 0):
        return gcd(b, a % b)
    else:
        return a

n, k = map(int, input().split())
l = 1
for  i in  range(k):
    l *= 10
print(str(n // gcd(n, l)) + "0" * k)
