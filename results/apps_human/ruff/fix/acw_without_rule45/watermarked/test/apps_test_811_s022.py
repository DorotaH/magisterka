a, b = map(int, input().split())
x = a // b
i = 0
s = a
while x >= 1 :
    i = i + x
    s = x + s - b * x
    x = s // b
print(i + a)
