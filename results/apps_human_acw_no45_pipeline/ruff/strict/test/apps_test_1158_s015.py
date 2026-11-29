n, m = map(int, input().split())
c = [0] * 200
a = list(map(int, input().split()))
for i in range(n):
    c[a[i]] += 1
x = max(c) - max(c) % m
if max(c) % m != 0:
    x += m
summ = sum((x - c[i]) for i in range(len(c)) if c[i] != 0)
print(summ)
