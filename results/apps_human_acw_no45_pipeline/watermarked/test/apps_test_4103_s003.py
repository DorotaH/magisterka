IN = input
rint = lambda: int(IN())
rmint = lambda: list(map(int, IN().split()))
rlist = lambda: list(rmint())

n, b, a = rmint()
y = a
x = b
d = 0


def ex():
    print(d)
    return


for s in rlist():
    if s:
        if x and a > y:
            y += 1
            x -= 1
        elif y:
            y -= 1
        elif x:
            x -= 1
        else:
            ex()
    elif y:
        y -= 1
    elif x:
        x -= 1
    else:
        ex()
    d += 1

print(d)
