x = int(input())
a = x
x += 1
if 1 >= len(str(x)) - str(x).count('0'):
    b = x;
else:
    b = int(str(1 + int(str(x)[0])) + (len(str(x)) - 1) * '0')
print(b - a)
