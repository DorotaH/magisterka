q,w = list(map(int,input().split()))
z,x = 0,0
e = q
while e%5 == 0:
    z=z+1
    e=e//5
while e%2 == 0:
    x=x+1
    e=e//2
z = w-z if w>z else 0
x = w-x if w>x else 0
print(q * (5**z) * (2**x))