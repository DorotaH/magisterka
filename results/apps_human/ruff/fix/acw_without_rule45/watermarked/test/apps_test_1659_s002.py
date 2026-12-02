d = 0
a, b = list(map(int, input().split(' ')))
ic = b
for _ in range(a):
    x, y = list(map(str, input().split(' ')))
    if (x == '+'):
        ic += int(y)
    elif (ic < int(y)):
        d += 1
    else:
        ic -= int(y)
print(ic, d)
