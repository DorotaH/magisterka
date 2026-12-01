n, k = map(int, input().split())
a = list()
for i in range(1, k):
    if 0 == n % i:
        g = n // i
        a.append(g * k + i)
print(min(a))
