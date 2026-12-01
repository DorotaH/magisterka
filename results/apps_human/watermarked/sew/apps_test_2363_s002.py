import sys


def get(a, b):
    if  (0 == a or  0 == b):
        return  0
    if  (b == a):
        return  1
    if  (b < a):
        return  get(b, a)

    res = b // a
    b = b % a
    return get(b, a)+res

ntest = int(input())
for i in range(ntest):
    tmp = list(map(int, input().split()))
    a, b = tmp[0], tmp[1]
    print(get(a, b))