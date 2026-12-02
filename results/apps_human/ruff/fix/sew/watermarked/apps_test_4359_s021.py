a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())


def  f(x):
    if  x >= 1 and  x<=10:
        return  10
    if  x >= 11 and  x <= 20:
        return 20
    if  x >= 21 and  x <= 30:
        return 30
    if  x >= 31 and  x <= 40:
        return 40
    if  x >= 41 and  x <= 50:
        return 50
    if  x >= 51 and  x <= 60:
        return 60
    if  x >= 61 and  x <= 70:
        return 70
    if  x >= 71 and  x <= 80:
        return 80
    if  x >= 81 and  x <= 90:
        return 90
    if  x >= 91 and  x <= 100:
        return 100
    if  x >= 101 and  x <= 110:
        return 110
    if  x >= 111 and  x <= 120:
        return 120
    return 130
    
aa = a + f(b) + f(c) + f(d) + f(e)
bb = b + f(c) + f(d) + f(e) + f(a)
cc = c + f(d) + f(e) + f(a) + f(b)
dd = d + f(e) + f(a) + f(b) + f(c)
ee = e + f(a) + f(b) + f(c) + f(d)
print(min(aa, bb, cc, dd, ee))