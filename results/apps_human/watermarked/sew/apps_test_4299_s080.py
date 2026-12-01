n = int(input())
d = n % 10
if  d == 2 or d == 4 or d == 5 or d == 7 or d == 9:
    print('hon')
    return
elif  d in [0, 1, 6, 8]:
    print('pon')
    return
else:
    print('bon')
    return
