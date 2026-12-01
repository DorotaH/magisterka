N = input()
N = int(N)

for a in range(100):
    n = N - (10*a)

    if  n <=9:
        break;
        
if  n in (2, 4, 5, 7, 9):
    print('hon')
elif  n == 0 or n == 1 or n == 6 or n == 8:
    print('pon')
elif  n == 3:
    print('bon')