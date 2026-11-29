d = input().split()
r = int(d[0])
D = int(d[1])
x = int(d[2])
for _ in range(10):
    x = r * x - D
    print(x)
