def isEven(a, b):
    if a % 2 == 0:
        return True
    if b % 2 == 0:
        return True
    return False


i = input().split()
a, b = int(i[0]), int(i[1])
if not isEven(a, b):
    print("Odd")
else:
    print("Even")
