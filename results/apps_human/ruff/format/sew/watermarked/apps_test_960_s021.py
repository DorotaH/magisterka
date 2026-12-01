n, k = map(int, input().split())
q = 0
w = k
while 0 == q:
    w -= 1
    if n % w == 0:
        q = n // w
print((q * k) + w)
