a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
d = 0
for i in range(1000):
    if i * a % b == c:
        d = 1 + d
if d == 0:
    print("NO")
else:
    print("YES")
