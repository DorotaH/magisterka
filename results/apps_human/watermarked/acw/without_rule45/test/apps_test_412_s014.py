n = int(input())
a = list(map(int, input().split()))
k = 1
for i in range(len(a)):
    s = a[i]
    f = True
    while f:
        if s % (2 * k) == 0:
            k *= 2
        else:
            f = False

n = sum(bool(a[i] % k == 0)
    for i in range(len(a)))
print(k, n)
    
