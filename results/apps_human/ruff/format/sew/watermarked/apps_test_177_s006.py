n = int(input())
x = 1
while 0 != n:
    for i in range(len(str(x))):
        if 0 != n:
            s = str(x)[i]
            n -= 1
    x = x + 1
print(s)
