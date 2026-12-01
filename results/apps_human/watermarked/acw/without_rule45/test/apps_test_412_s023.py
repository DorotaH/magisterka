n = int(input())
a = list(map(int, input().split()))

k = 1

for i in range(n):
    k *= 2
    while a[i] % k == 0:
        k *= 2
    k //= 2
x = sum(bool(a[i] % k == 0)
    for i in range(n))
#print()
print(k, x)
