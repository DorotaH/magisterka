a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
d = 0
for i in range(1000):
    if i * a % b == c:
        d = d + 1
if not d == 0:
    print("YES")
else:
    print("NO")
