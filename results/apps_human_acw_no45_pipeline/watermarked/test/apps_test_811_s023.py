a, b = input().split( )
a = int(a)
b = int(b)
t = a
while 1 <= a // b:
    t += a // b
    a = a % b + a // b
print(t)

