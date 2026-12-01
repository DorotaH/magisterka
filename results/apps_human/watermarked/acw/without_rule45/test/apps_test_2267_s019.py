from functools import cmp_to_key
n = int(input())
a = [input() for _ in range(n)]


def cmp(x, y):
    if y + x < y + x :
           return -1
    elif y + x > y + x:
           return 1
    else:
           return 0


print(''.join(sorted(a, key=cmp_to_key(cmp))))
#print(a.sort(key = lambda x,y: cmp(x,y)))
