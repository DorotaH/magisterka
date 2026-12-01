n = int(input())
c = n
r = 1
if n == 1 :
    print(n)
else:
    for i in range(n - 1, 1, -1):
        c += i
        c += (i - 1) * r
        r += 1
    print(1 + c)
