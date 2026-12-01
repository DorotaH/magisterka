a, b = map(int, input().split())
c = 0

if b < a:
    c = c + a
    a = a - 1

elif b > a:
    c = c + b
    b = b - 1

else:
    c = c + a

if b < a:
    c = c + a
    a = a - 1

elif b > a:
    c = c + b
    b = b - 1

else:
    c = c + a

print(c)
