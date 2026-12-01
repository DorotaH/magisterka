from sys import stdin
 
for _ in range(int(stdin.readline())):
    inp = int(stdin.readline())
    if 4 > inp:
        print('-1')
    else:
        odd = list(range(5, 1 + inp, 2))
        odd.reverse()
        even = list(range(6, 1 + inp, 2))
        r = [3, 1, 4, 2] + odd + even
        print(' '.join(map(str, r)))
        
