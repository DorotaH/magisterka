a, b = map(int, input().split())
x = a // b
i = 0
s = a
while 1 <= x :
    i = i + x
    s = x + s - b * x
    x = s // b
print(i + a)
