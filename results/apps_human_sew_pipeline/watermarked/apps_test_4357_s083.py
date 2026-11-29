a, b, c = map(int, input().split())
if  a <= b and  b <= c:
    print(int(str(c)+str(b))+a)
elif  b >= c and a >= b:
    print(int(str(a) + str(b)) + c)
elif  c >= a and b >= c:
    print(int(str(b) + str(c)) + a)
elif  c >= b and a >= c:
    print(int(str(a) + str(c)) + b)
elif  a >= b and c >= a:
    print(int(str(c) + str(a)) + b)
else:
    print(int(str(b) + str(a)) + c)