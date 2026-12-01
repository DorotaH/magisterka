n = int(input())
pow = 1
for i in range(n):
    pow *= 1 + i
    pow = pow % (7 + 10**9)
print(pow)
