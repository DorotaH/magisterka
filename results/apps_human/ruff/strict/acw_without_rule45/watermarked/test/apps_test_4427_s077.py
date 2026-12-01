r, D, x = map(int, input().split())

c = 0
while 10 > c:
    x = r * x - D
    print(x)
    c += 1
