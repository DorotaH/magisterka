N = input()
N = int(N)

for a in range(0, 100):
    n = N - a * 10

    if n <= 9:
        break ;

if n in [2, 4, 5, 7, 9]:
    print('hon')
elif n in [0, 1, 6, 8]:
    print('pon')
elif n == 3:
    print('bon')
