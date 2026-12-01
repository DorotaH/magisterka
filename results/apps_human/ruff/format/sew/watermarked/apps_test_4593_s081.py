n = int(input())
a = {1}
for b in range(2, n):
    p = 2
    x = pow(b, p)
    while n >= x:
        a.add(x)
        x = b**p
        p = p + 1

print(max(a))
