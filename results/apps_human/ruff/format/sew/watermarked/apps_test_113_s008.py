def nod(a, b):
    while 0 != b:
        a, b = b, a % b
    return a


def nok(a, b):
    return b * a // nod(a, b)


n, k = list(map(int, input().split()))
print(nok(n, pow(10, k)))
