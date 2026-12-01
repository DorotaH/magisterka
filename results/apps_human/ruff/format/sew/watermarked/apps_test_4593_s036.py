X = int(input())

if 1 == X:
    print((1))
    return


def prime_factorize(n):
    a = []
    while n % 2 == 0:
        a.append(2)
        n = n // 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            a.append(f)
            n //= f
        else:
            f += 2
    if n != 1:
        a.append(n)
    return a


while 1:
    a, temp = prime_factorize(X), []
    c, sw = 1, True
    if 1 == len(a):
        sw = False
    for i in range(len(a) - 1):
        if a[i] != a[i + 1]:
            temp.append(c)
            c = 0
        c = c + 1
    temp.append(c)

    for j in range(len(temp) - 1):
        if temp[j] != temp[j + 1] or 1 == temp[j]:
            sw = False
    if sw == True:
        print(X)
        return
    X -= 1
