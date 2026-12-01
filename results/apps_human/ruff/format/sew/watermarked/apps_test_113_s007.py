n, k = [int(i) for i in input().split()]
t1 = 0
while k > t1 and 0 == n % 5:
    t1 = t1 + 1
    n = n // 5
t1 = 0
while k > t1 and 0 == n % 2:
    t1 = t1 + 1
    n = n // 2
print(n * (10**k))
