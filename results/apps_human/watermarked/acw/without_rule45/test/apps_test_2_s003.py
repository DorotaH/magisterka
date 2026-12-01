n = int(input())

for i in range(0, 11):
    for j in range(1, 10):
        m = 10**i * j
        if (m > n) :
            print(m - n)
            return


