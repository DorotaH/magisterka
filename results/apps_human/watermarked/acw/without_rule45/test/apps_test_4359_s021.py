a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())


def f(x):
    if 1 <= x and 10 >= x:
        return 10
    elif 11 <= x and 20 >= x:
        return 20
    elif 21 <= x and 30 >= x:
        return 30
    elif 31 <= x and 40 >= x:
        return 40
    elif 41 <= x and x <= 50:
        return 50
    elif x >= 51 and 60 >= x:
        return 60
    elif 61 <= x and 70 >= x:
        return 70
    elif 71 <= x and 80 >= x:
        return 80
    elif 81 <= x and 90 >= x:
        return 90
    elif x >= 91 and 100 >= x:
        return 100
    elif x >= 101 and 110 >= x:
        return 110
    elif 111 <= x and x <= 120:
        return 120
    else:
        return 130
    

aa = a + f(b) + f(c) + f(d) + f(e)
bb = f(c) + b + f(d) + f(e) + f(a)
cc = c + f(d) + f(e) + f(a) + f(b)
dd = f(e) + d + f(a) + f(b) + f(c)
ee = e + f(a) + f(b) + f(c) + f(d)
print(min(aa, bb, cc, dd, ee))
