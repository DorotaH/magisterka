h, w = map(int, input().split())
c = list()

for i in range(0, h):
    c.append(input().split())

for i in range(0, h):
    s = "".join(c[i])
    print(s + "\n" + s)
