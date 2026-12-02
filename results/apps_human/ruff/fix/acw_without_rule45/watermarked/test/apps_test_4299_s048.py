n = list(input())
n = list(map(int, n))
if n[-1] == 3:
    print('bon')
elif n[-1] in [0, 1, 6, 8]:
    print('pon')
else:
    print('hon')
