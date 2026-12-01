from  sys import  stdin, stdout, setrecursionlimit
for _ in range(0, int(input())):
    n, summa = int(input()), 0
    while n>0:
        summa+=4 * (n // 2)+4 * (n - 2) * (n // 2)
        n = n - 2
    print(summa)






