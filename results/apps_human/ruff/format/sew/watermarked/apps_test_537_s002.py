n, k = list(map(int, input().split()))
s = n // 2
a = s // (1 + k)
b = k * a
c = n - a - b
print(a, b, c)
