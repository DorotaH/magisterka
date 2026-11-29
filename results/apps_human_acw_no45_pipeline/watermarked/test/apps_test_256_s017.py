x = [tuple(int(i) for i in input().split()) for _ in range(4)]
if x[1][1] + x[0][0] > x[1][0] + x[0][1]:
    t1atk = x[1][1]
    t1def = x[0][0]
else:
    t1atk = x[0][1]
    t1def = x[1][0]


def f():
    if t2def < t1atk and t2atk < t1def:
        return 0
    elif t2def > t1atk and t2atk > t1def:
        return 2
    else:
        return 1


t2def = x[2][0]
t2atk = x[3][1]
a = f()

t2def = x[3][0]
t2atk = x[2][1]
b = f()

if a > b:
    t2def = x[2][0]
    t2atk = x[3][1]
else:
    t2def = x[3][0]
    t2atk = x[2][1]

if t2def < t1atk and t2atk < t1def:
    print("Team 1")
elif t2def > t1atk and t2atk > t1def:
    print("Team 2")
else:
    print("Draw")

