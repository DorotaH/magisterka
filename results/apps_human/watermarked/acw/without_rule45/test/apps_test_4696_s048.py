def isEven(a, b):
    return True if a % 2 == 0 else bool(b % 2 == 0)


i = input().split()
a = int(i[0])
b = int(i[1])
if isEven(a, b):
    print('Even')
else:
    print('Odd')
