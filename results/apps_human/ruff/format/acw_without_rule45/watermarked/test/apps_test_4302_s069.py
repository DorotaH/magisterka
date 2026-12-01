a, b = map(int, input().split())
c = 0

if a > b:
    c = a + c
    a = a - 1

elif a < b:
    c = b + c
    b = b - 1

else:
    c = a + c

if a > b:
    c = a + c
    a = a - 1

elif a < b:
    c = b + c
    b = b - 1

else:
    c = a + c

print(c)
