N = int(input())


def luca(n):
    a = 1
    b = 2
    for i in range(n):
        a, b = b + a, a
    return b


print(luca(N))
