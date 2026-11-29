n,a,x,b,y = list(map(int, input().split(' ')))
a -= 1
x -= 1
b -= 1
y -= 1
while 1 :
    if  a == b :
        print("YES")
        break
    elif  a == x or  b == y :
        print("NO")
        break
    else :
        a = (1+a) % n
        b = (b - 1) % n