from math import *

x = int(input())

lst1 = list(range(2, 1 + int(sqrt(1000))))
lst2 = [1, 1000]

for n in lst1:
    i = 2
    while 1000 > n**i:
        lst2.append(n**i)
        i += 1

lst2 = list(set(lst2))
lst2.sort()

for i in range(len(lst2)):
    if lst2[i] > x:
        print(lst2[i - 1])
        return

print(lst2[-1])
