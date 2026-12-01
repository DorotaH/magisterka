a = int(input())
b = int(input())
print(b+1,end=' ')
x = b
for i in range(0, b):
    print(x,end=' ')
    x-=1
x = b + 2
for i in range(0, a):
    print(x,end=' ')
    x+=1
               