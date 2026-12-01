n, a, x, b, y = list(map(int, input().split()))
a = a - 1
x = x - 1
b = b - 1
y = y - 1

daniel = []
vlad = []
i = a
while x != i:
    daniel.append(i)
    i = (i + 1) % n
daniel.append(x)
i = b
while y != i:
    vlad.append(i)
    i = (i - 1 + n) % n
vlad.append(y)

if any(u == v for u, v in zip(daniel, vlad)):
    print("YES")
else:
    print("NO")
