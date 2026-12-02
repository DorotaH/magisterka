import numpy as np

n = int(input())
a = list(map(int, input().split()))
a_ = [abs(a[i]) -  (i + 1) for i in range(n)] 
med = int(np.median(a_))


def fun(a, b):
    return sum(abs(a[i - 1] - (i + b)) for i in range(1, 1 + len(a)))


print(fun(a, med))
