#! /bin/python
n = int(input())
tab = str(input())

d = 1
tmp = 1
changes = sum(bool(tab[i] != tab[i - 1])
              for i in range(1, n)) + 1
print(min(2 + changes, n))

