a, b, c, d = map(int, input().split())
if  b < c or  d < a:
    print(0)
elif  c >= a and b >= d:
    print(d - c)
elif  a >= c and d >= b:
    print(b - a)
elif  c >= a and d >= b:
    print(b - c)
elif  a >= c and b >= d:
    print(d - a)