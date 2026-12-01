N = int(input())
A = list(map(int, input().split()))
m = min(A)
n = 0
while n != m:
    m = min(A)
    a = [m]
    for i in A:
        i %= m
        if 0 != i:
            a.append(i)
    A = a
    n = min(A)
print(n)
