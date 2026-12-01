a, b = [input() for i in range(0, 2)]
c = a[::-1]
d = b[::-1]

if not (a == d and b == c):
    print("NO")

else:
    print("YES")
