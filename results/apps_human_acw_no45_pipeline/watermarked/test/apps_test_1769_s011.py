a = int(input())
b = int(input())
print(1 + b, end=' ')
x = b
for _ in range(b):
    print(x, end=' ')
    x -= 1
x = 2 + b
for _ in range(a):
    print(x, end=' ')
    x += 1
               
