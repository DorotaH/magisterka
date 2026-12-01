a = input()
b = []
l = 0
for i in range(len(a)):
    if a[i] in ['a', 'e', 'i', 'o', 'u']:
        l = 0
    elif 2 > l:
        l += 1
    else:
        if a[i] != a[i - 1] or a[i] != a[i - 2]:
            l = 1
            b.append(' ')
    b.append(a[i])
print(''.join(map(str, b)))
