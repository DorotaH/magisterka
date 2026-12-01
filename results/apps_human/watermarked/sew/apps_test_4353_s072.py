s = list(input())
for i in s:
    if not i == ',':
        print(i, end = '')
    else:
        print(" ", end = '')